#!/usr/bin/env python3
"""
آماده‌سازی پروژه برای GitHub
Prepare project for GitHub upload
"""
import os
import shutil

def clean_project_for_github():
    """Clean project files for GitHub upload"""
    print("🧹 Cleaning project for GitHub...")
    print("=" * 50)
    
    # Files to remove (contain sensitive data or are temporary)
    files_to_remove = [
        ".env",  # Contains real API keys
        "test_new_keys.py",  # Contains API keys
        "comprehensive_api_test.py",  # May contain keys
        "debug_new_signature.py",
        "test_new_vpn.py",
        "simple_api_test.py",
        "test_signature_methods.py",
        "gui_new_keys_test.py",
        "setup_new_keys.py",
        "test_new_vpn_quick.py",
        "simple_network_check.py",
        "current_status.py",
        "final_test_new_keys.py",
    ]
    
    # Directories to clean
    dirs_to_clean = [
        "__pycache__",
        "build",
        "dist",
        ".vs",
        ".vscode",
    ]
    
    removed_files = []
    removed_dirs = []
    
    # Remove sensitive files
    for file in files_to_remove:
        if os.path.exists(file):
            try:
                os.remove(file)
                removed_files.append(file)
                print(f"🗑️  Removed: {file}")
            except Exception as e:
                print(f"❌ Error removing {file}: {e}")
    
    # Remove temporary directories
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            try:
                shutil.rmtree(dir_name)
                removed_dirs.append(dir_name)
                print(f"🗑️  Removed directory: {dir_name}")
            except Exception as e:
                print(f"❌ Error removing {dir_name}: {e}")
    
    # Clean __pycache__ in subdirectories
    for root, dirs, files in os.walk("."):
        for dir_name in dirs:
            if dir_name == "__pycache__":
                pycache_path = os.path.join(root, dir_name)
                try:
                    shutil.rmtree(pycache_path)
                    print(f"🗑️  Removed: {pycache_path}")
                except Exception as e:
                    print(f"❌ Error removing {pycache_path}: {e}")
    
    print(f"\n✅ Cleaned {len(removed_files)} files and {len(removed_dirs)} directories")
    
    return True

def verify_important_files():
    """Verify important files exist"""
    print("\n🔍 Verifying important files...")
    
    important_files = [
        "README_GITHUB.md",
        ".gitignore", 
        "LICENSE",
        "requirements.txt",
        "main.py",
        "config.py",
        "src/api/bitunix_client.py",
        "src/gui/main_window.py",
        ".env.example"
    ]
    
    missing_files = []
    
    for file in important_files:
        if os.path.exists(file):
            print(f"✅ Found: {file}")
        else:
            print(f"❌ Missing: {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n⚠️  {len(missing_files)} important files are missing!")
        return False
    else:
        print(f"\n✅ All {len(important_files)} important files are present!")
        return True

def show_github_instructions():
    """Show GitHub upload instructions"""
    print("\n📋 GITHUB UPLOAD INSTRUCTIONS")
    print("=" * 50)
    
    print("1️⃣ Create new repository on GitHub:")
    print("   - Go to github.com")
    print("   - Click 'New repository'")
    print("   - Name: bitunix-trading-bot")
    print("   - Description: Professional cryptocurrency futures trading bot")
    print("   - Set to Public or Private")
    print("   - Don't initialize with README (we have our own)")
    
    print("\n2️⃣ Run these commands in terminal:")
    print("   git add .")
    print("   git commit -m 'Initial commit: Bitunix trading bot'")
    print("   git branch -M main")
    print("   git remote add origin https://github.com/YOURUSERNAME/bitunix-trading-bot.git")
    print("   git push -u origin main")
    
    print("\n3️⃣ After upload, update README:")
    print("   - Rename README_GITHUB.md to README.md")
    print("   - Update GitHub username in clone URL")
    print("   - Add screenshots if desired")
    
    print("\n✅ Your bot will be ready for public use!")

def main():
    """Main function"""
    print("🚀 GITHUB PREPARATION SCRIPT")
    print("=" * 60)
    
    # Step 1: Clean project
    clean_ok = clean_project_for_github()
    
    # Step 2: Verify files
    verify_ok = verify_important_files()
    
    if clean_ok and verify_ok:
        print("\n🎉 PROJECT READY FOR GITHUB!")
        show_github_instructions()
    else:
        print("\n❌ Some issues need to be resolved first")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")
