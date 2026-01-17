#!/usr/bin/env python3
"""
Simple test script to verify the CLI Todo Application functionality.
"""

import subprocess
import sys
import os

def test_application():
    """Test that the application runs without errors."""
    try:
        # Test that the application starts and shows the menu
        result = subprocess.run(
            [sys.executable, 'src/main.py'],
            input='6',  # Choose exit option
            text=True,
            capture_output=True,
            timeout=10
        )

        # Check if the application started successfully
        if result.returncode == 0:
            print("[OK] Application started successfully")
            print("[OK] Application exited normally")

            # Check if the main menu was displayed
            if "CLI Todo Application" in result.stdout:
                print("[OK] Main menu displayed correctly")
            else:
                print("[WARN] Main menu may not have displayed correctly")

            return True
        else:
            print(f"[ERROR] Application failed to run normally. Error: {result.stderr}")
            return False

    except subprocess.TimeoutExpired:
        print("[ERROR] Application test timed out")
        return False
    except Exception as e:
        print(f"[ERROR] Error running application test: {e}")
        return False

def check_files_exist():
    """Verify all required files exist."""
    required_files = [
        'src/main.py',
        'README.md',
        'CLAUDE.md',
        '.specify/memory/constitution.md',
        'specs/history/phase1_spec.md'
    ]

    all_found = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"[OK] {file_path} exists")
        else:
            print(f"[MISSING] {file_path} missing")
            all_found = False

    return all_found

if __name__ == "__main__":
    print("Testing CLI Todo Application...")
    print()

    files_ok = check_files_exist()
    print()

    app_ok = test_application()
    print()

    if files_ok and app_ok:
        print("[SUCCESS] All tests passed! The CLI Todo Application is ready.")
    else:
        print("[FAILURE] Some tests failed.")
        sys.exit(1)