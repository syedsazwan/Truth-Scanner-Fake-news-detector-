import subprocess
import time
import sys
import os
import webbrowser

def run_app():
    # Get the base directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(base_dir, "backend")
    frontend_dir = os.path.join(base_dir, "frontend")

    print("🚀 Starting Fake News Detector...")
    
    # 1. Start Backend
    print("📦 Launching FastAPI Backend (Port 8000)...")
    backend_process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"],
        cwd=backend_dir
    )

    # Give backend a moment to start
    time.sleep(2)

    # 2. Start Frontend
    print("🎨 Launching Streamlit Frontend (Port 8501)...")
    frontend_process = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "app.py", "--server.port", "8501"],
        cwd=frontend_dir
    )

    print("\n✅ Both services are running!")
    print("🔗 Frontend: http://localhost:8501")
    print("🔗 Backend Docs: http://localhost:8000/docs")
    print("\nPress Ctrl+C to stop both services.")

    # Open the browser automatically
    try:
        webbrowser.open("http://localhost:8501")
    except:
        pass

    try:
        # Keep the script running
        while True:
            time.sleep(1)
            if backend_process.poll() is not None:
                print("❌ Backend process stopped unexpectedly.")
                break
            if frontend_process.poll() is not None:
                print("❌ Frontend process stopped unexpectedly.")
                break
    except KeyboardInterrupt:
        print("\nStopping services...")
        backend_process.terminate()
        frontend_process.terminate()
        print("Goodbye! 👋")

if __name__ == "__main__":
    run_app()
