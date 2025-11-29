import subprocess
import sys
import importlib.util

required_packages = [
    "fastapi",
    "uvicorn",
    "jinja2",
    "python_dotenv",
    "requests"
]

def check_command(cmd):
    try:
        result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if result.returncode == 0:
            print(f"[✅] {' '.join(cmd)}: {result.stdout.strip()}")
        else:
            print(f"[❌] {' '.join(cmd)}: Not found or error")
    except FileNotFoundError:
        print(f"[❌] {' '.join(cmd)}: Command not found")

def check_python_package(package):
    if importlib.util.find_spec(package):
        print(f"[✅] Python package '{package}' is installed")
    else:
        print(f"[❌] Python package '{package}' is NOT installed")

def main():
    print("🔍 Checking system requirements for SPI-X (Web Version)...\n")

    check_command(["python", "--version"])
    check_command(["pip", "--version"])

    print("\n📦 Checking Python packages:")
    for pkg in required_packages:
        check_python_package(pkg)

    print("\n🔧 Checking Git:")
    check_command(["git", "--version"])

    print("\n🐳 Checking Docker:")
    check_command(["docker", "--version"])

    print("\n✅ Requirement check complete!")

if __name__ == "__main__":
    main()
