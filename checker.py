# This project demonstrates how antivirus software and security systems detect file tampering 
# First run creates test folder
# Second run scans every file, computes unique fingerprint (SHA-256) for each, and saves them to .json file
# Third run re-scans everything, compares new fingerprints to saved ones and reports what changed/stayed the same

import os
import hashlib
import json

# Hashing function
def hash_file(filepath):
    sha256 = hashlib.sha256() # takes any file and produces 64-char string
    with open(filepath, "rb") as f: # opens file in read binary -> works for any file type
        for chunk in iter(lambda: f.read(4096), b""): # reads file in small pieces amd stops when empty
            sha256.update(chunk) # loads chunk in SHA-256 calculator
    return sha256.hexdigest() # produces final fingerprint

# Scanning folder
def scan_folder(folder):
    manifest = {}
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename) # builds full folder path
        if os.path.isfile(filepath): # validates filepath
            manifest[filename] = hash_file(filepath)
    return manifest # returns dictionary with filename, fingerprint

# Saving manifest
def save_manifest(manifest, output_file="manifest.json"):
    with open(output_file, "w") as f:
        json.dump(manifest, f, indent=2) # converts dictionary into human-readable JSON
    print("Manifest saved to manifest.json")

# Check for changes
def check_manifest(folder, manifest_file="manifest.json"):
    if not os.path.exists(manifest_file): # check if JSON file exists
        print("No manifest found. Run a scan first.")
        return

    with open(manifest_file, "r") as f: # opens in read mode
        old_manifest = json.load(f)

    new_manifest = scan_folder(folder) # scans folder now

    # Check 3 cases
    print("\nResults: ")
    for filename, old_hash in old_manifest.items():
        if filename not in new_manifest:
            print(f"DELETED:  {filename}")
        elif new_manifest[filename] != old_hash:
            print(f"CHANGED:  {filename}")
        else:
            print(f"OK:       {filename}")

    for filename in new_manifest:
        if filename not in old_manifest:
            print(f"NEW FILE: {filename}")

# Main 
folder = "test_folder"

if not os.path.exists(folder):
    os.makedirs(folder)
    print(f"Created '{folder}'. Add some files to it, then run again.")
else:
    if not os.path.exists("manifest.json"): # first time running - scan and save
        print("Scanning foldeyesr and saving manifest...")
        manifest = scan_folder(folder)
        save_manifest(manifest)
    else: # if manifest exist, check for changes 
        print("Checking for changes...")
        check_manifest(folder)