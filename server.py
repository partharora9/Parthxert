from fastapi import FastAPI, BackgroundTasks, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
import uvicorn
import asyncio
from datetime import datetime
from typing import List
import traceback

# Import modules
from modules.all_scans import SCAN_MAP
from utils.pdf_gen import create_pdf

app = FastAPI(title="PentestBot Ultimate")

# Ensure static/reports exists
import os
os.makedirs("static/reports", exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

# Store results in memory
scan_results = {}

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/scan")
async def start_scan(
    background_tasks: BackgroundTasks,
    target: str = Form(...), 
    scans: List[str] = Form(...) 
):
    print(f"Received scan request for {target}") # Debug
    scan_id = datetime.now().strftime("%Y%m%d%H%M%S")
    
    # Check if 'all' is selected
    if "all" in scans:
         selected_keys = list(SCAN_MAP.keys())
    else:
         selected_keys = scans

    # Initialize results
    scan_results[scan_id] = {
        "status": "running", 
        "target": target, 
        "data": {},
        "logs": [
            f"[{datetime.now().strftime('%H:%M:%S')}] Request received.",
            f"[{datetime.now().strftime('%H:%M:%S')}] Target: {target}",
            f"[{datetime.now().strftime('%H:%M:%S')}] Modules selected: {len(selected_keys)}"
        ]
    }
    
    background_tasks.add_task(perform_scan, scan_id, target, selected_keys)
    
    return {"scan_id": scan_id, "status": "started"}

@app.get("/results/{scan_id}")
async def get_results(scan_id: str):
    if scan_id not in scan_results:
        return JSONResponse(status_code=404, content={"message": "Scan not found"})
    return scan_results[scan_id]

@app.get("/download/{scan_id}")
async def download_report(scan_id: str):
    if scan_id not in scan_results or "report_path" not in scan_results[scan_id]:
         return JSONResponse(status_code=404, content={"message": "Report not ready"})
    return FileResponse(scan_results[scan_id]["report_path"], filename=f"PentestReport_{scan_id}.pdf")

def perform_scan(scan_id, target, selected_scans):
    print(f"Starting background scan {scan_id}")
    if not target.startswith("http"):
        url = "http://" + target
    else:
        url = target
        
    results = {}
    
    try:
        total = len(selected_scans)
        count = 0
        
        for key in selected_scans:
            if key in SCAN_MAP:
                count += 1
                try:
                    # Log start
                    log_msg = f"[{count}/{total}] Running module: {key.upper()}..."
                    print(log_msg)
                    scan_results[scan_id]["logs"].append(log_msg)
                    
                    # Run Scan
                    val = SCAN_MAP[key](url)
                    results[key] = val
                    
                    # Update Data incrementally
                    scan_results[scan_id]["data"][key] = val
                    scan_results[scan_id]["logs"].append(f"   -> Completed {key.upper()}")
                    
                except Exception as e:
                    err_msg = f"   -> Error in {key}: {str(e)}"
                    print(err_msg)
                    results[key] = f"Error: {str(e)}"
                    scan_results[scan_id]["logs"].append(err_msg)
        
        # Generate PDF
        scan_results[scan_id]["logs"].append("Generating PDF Report...")
        try:
            pdf_path = create_pdf(results, target)
            scan_results[scan_id]["report_path"] = pdf_path
        except Exception as pdf_e:
             scan_results[scan_id]["logs"].append(f"PDF Generation Failed: {pdf_e}")

        scan_results[scan_id]["status"] = "completed"
        scan_results[scan_id]["logs"].append("Scan Process Finished Successfully.")
        print(f"Scan {scan_id} completed.")
        
    except Exception as e:
        scan_results[scan_id]["status"] = "failed"
        scan_results[scan_id]["error"] = str(e)
        scan_results[scan_id]["logs"].append(f"CRITICAL FAILURE: {str(e)}")
        print(f"Scan {scan_id} failed: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8080)
