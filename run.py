#!/usr/bin/env python
"""
Main launcher for Plant Disease Detector
Usage:
    python run.py
    python app/server.py serve
"""
import sys
import uvicorn

if __name__ == "__main__":
    port = 8080
    host = "0.0.0.0"
    
    for i, arg in enumerate(sys.argv):
        if arg == "--port" and i + 1 < len(sys.argv):
            port = int(sys.argv[i + 1])
        elif arg == "--host" and i + 1 < len(sys.argv):
            host = sys.argv[i + 1]

    print("=" * 60)
    print("Plant Disease Detector Server")
    print(f"Running at: http://localhost:{port}/")
    print("=" * 60)
    
    uvicorn.run("app.server:app", host=host, port=port, reload=False)
