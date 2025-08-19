#!/usr/bin/env python3
"""
Startup script for the entire Competitor Analysis project
Runs both the React frontend and Python backend
"""

import subprocess
import sys
import time
import os
from pathlib import Path

def run_command(command, cwd=None, shell=True):
    """Run a command and return the process"""
    print(f"🚀 Running: {command}")
    if cwd:
        print(f"📁 Directory: {cwd}")
    
    return subprocess.Popen(
        command,
        shell=shell,
        cwd=cwd,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        universal_newlines=True,
        bufsize=1
    )

def main():
    print("🎯 Competitor Analysis Project Startup")
    print("=" * 50)
    
    # Get the project root directory
    project_root = Path(__file__).parent
    backend_dir = project_root / "backend"
    
    # Check if backend directory exists
    if not backend_dir.exists():
        print("❌ Backend directory not found!")
        print("Please ensure you're in the project root directory.")
        sys.exit(1)
    
    # Check if Python is available
    try:
        subprocess.run([sys.executable, "--version"], check=True, capture_output=True)
    except subprocess.CalledProcessError:
        print("❌ Python is not available!")
        sys.exit(1)
    
    # Check if Node.js is available
    try:
        subprocess.run(["node", "--version"], check=True, capture_output=True)
    except subprocess.CalledProcessError:
        print("❌ Node.js is not available!")
        print("Please install Node.js to run the React frontend.")
        sys.exit(1)
    
    print("✅ Prerequisites check passed")
    print()
    
    # Start the backend
    print("🐍 Starting Python Backend...")
    backend_process = run_command(
        f"{sys.executable} start_backend.py",
        cwd=backend_dir
    )
    
    # Wait a moment for backend to start
    time.sleep(3)
    
    # Start the frontend
    print("⚛️  Starting React Frontend...")
    frontend_process = run_command("npm run dev", cwd=project_root)
    
    print()
    print("🎉 Both servers are starting up!")
    print("📍 Backend API: http://localhost:8000")
    print("📍 Frontend App: http://localhost:5173 (or next available port)")
    print("📚 API Docs: http://localhost:8000/docs")
    print()
    print("Press Ctrl+C to stop both servers")
    print("=" * 50)
    
    try:
        # Monitor both processes
        while True:
            # Check if backend is still running
            if backend_process.poll() is not None:
                print("❌ Backend process stopped unexpectedly")
                break
            
            # Check if frontend is still running
            if frontend_process.poll() is not None:
                print("❌ Frontend process stopped unexpectedly")
                break
            
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n🛑 Shutting down servers...")
        
        # Terminate processes
        if backend_process.poll() is None:
            backend_process.terminate()
            print("✅ Backend stopped")
        
        if frontend_process.poll() is None:
            frontend_process.terminate()
            print("✅ Frontend stopped")
        
        print("👋 Goodbye!")

if __name__ == "__main__":
    main()
