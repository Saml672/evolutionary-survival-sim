FEATURES TO ADD:
    (QOL)
    - rewrite the deer script and add an animal parent script to make adding more animals easier
    (FLORA)

    
    (FEATURES)
    - Wood can be used to make starter weapons and tools
    - add a wolf to eat deer
    - add reproduction so animals can populate or go extinct
    (UI)
    - Add a Inventory for each human (so they can carry and craft stuff)
    (FIXES)
    - Behavioral tweaks to fear and berry hunting are needed for deer
    - account for deer sprite dimensions when checking land boundaries
    
    - make flora generation method more flexible (allow parameter input and fix random parameter causing deletion of some flora. 300 could be 250 flora because of it)

    - while zoomed in or out objects shift a bit delayed (annoying needs fixing)

    - fix debug_tools.spawn_at_mouse (objects don't spawn on mouse positon.) (most likely a problem with camera and zoom)


GIT COMMANDS:
# Check which files you changed
git status

# Save a new feature milestone
git add .
git commit -m "feat: add camera pan and zoom controls"
git push

# Optional: Test a risky feature on a separate branch
git checkout -b feat-camera
git checkout main

# Inspect your changes
git diff



