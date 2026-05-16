import subprocess
from dotenv import load_dotenv

def main():
    print("🔄 Loading environment configuration...")
    load_dotenv()
    
    print("🚀 Starting ADK Web UI for development...")
    print("🔗 URL: http://localhost:8000\n")
    
    try:
        subprocess.run(["uv", "run", "adk", "web"])
    except KeyboardInterrupt:
        print("\n🛑 Server stopped.")

if __name__ == "__main__":
    main()
