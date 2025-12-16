import os  # for the files and folders
import shutil  # for copying
from tqdm import tqdm

CONSOLE = "[CONSOLE] "  # This is for better readability in the sea of terminal text
powerOn = True

# Creates chapter folder
def AddChapter(UserInput, VolumeInput, filePath):
    volumeName = f"Volume_{VolumeInput}"
    chapterName = f"Chapter_{UserInput}"
    if not os.path.exists(f"{filePath}/Volumes/{volumeName}/Chapters/{chapterName}"):
        try:
            os.makedirs(f"{filePath}/Volumes/{volumeName}/Chapters/{chapterName}")
            print(f"{CONSOLE} Successfully added {chapterName}.")
        except Exception as e:
            print(f"{CONSOLE} Failed, {e}") 
    else:
        print(f"{CONSOLE} Failed, {chapterName} already exists.")
    return

# Creates volume folder
def AddVolume(UserInput, filePath):
    volumeName = f"Volume_{UserInput}"

    try:
        os.makedirs(f"{filePath}/Volumes/{volumeName}")
        os.makedirs(f"{filePath}/Volumes/{volumeName}/Covers")
        os.makedirs(f"{filePath}/Volumes/{volumeName}/Icons")
        os.makedirs(f"{filePath}/Volumes/{volumeName}/Chapters")
        os.makedirs(f"{filePath}/Volumes/{volumeName}/Storyboards")
        os.makedirs(f"{filePath}/Volumes/{volumeName}/Mobile")
        print(f"{CONSOLE} Successfully added {volumeName}.")
    except Exception as e:
        print(f"{CONSOLE} Failed, {e}")
    return

def RenameChapterPages(chapterInput, VolumeInput, filePath):
    
    volumeName = f"Volume_{VolumeInput}"
    
    if not os.path.exists(f"{filePath}/Volumes/{volumeName}"):
        print(f"{CONSOLE} Failed, {volumeName} doesn't exist.")
        return
    chapterName = f"Chapter_{chapterInput}"
    #if not os.path.exists(f"{filePath}/{volumeName}/{chapterName}"):
    #    print(f"{CONSOLE} Failed, {chapterName} doesn't exist.")
    #    return

    renamePath = f"{filePath}/Volumes/{volumeName}/Chapters/{chapterName}"
    
    try:
        files = os.listdir(renamePath)
        total_files = len(files)

    # Remove non-image files
        print(f"{CONSOLE} Checking for non-image files...") 
        for file in files:
            if not file.lower().endswith(('.png', '.jpg', '.jpeg')):
                print(f"{CONSOLE} Skipping non-image file: {file}")
                files.remove(file)
                total_files -= 1
    
    # sort files to ensure correct order
        files.sort()
        
        with tqdm(total=total_files, desc="Renaming pages", unit="page") as pbar:
            for index, filename in enumerate(files, start=1):
                pageNumber = formatNumber(index)
                new_name = f"{chapterName}_{pageNumber}.jpg"
                os.rename(os.path.join(renamePath, filename), os.path.join(renamePath, new_name))
                pbar.update(1)
        
        print(f"{CONSOLE} Successfully renamed pages in {chapterName}.")
    except Exception as e:
        print(f"{CONSOLE} Failed, {e}")
    return


def formatNumber(num):
    if num < 10:
        return f'00{num}'
    elif num < 100:
        return f'0{num}'
    else:
        return str(num)

################################################################
# Assigns functions based on menu input
def ValidateInput(UserInput):
    global filePath
    # Make Chapter Folder
    if UserInput == 1:
        print("")
        print("Please enter volume number.")
        volumeInput = int(input("Volume: "))
        print("Please enter chapter number.")
        chapterInput = int(input("Chapter: "))
        AddChapter(chapterInput, volumeInput, filePath)
        return
    
    # Make Volume Folder
    elif UserInput == 2:
        print("")
        print("Please enter volume number.")
        volumeInput = int(input("Volume: "))
        AddVolume(volumeInput, filePath)
        return
    
    # Rename Chapter Pages
    elif UserInput == 3:
        print("")
        print("Please enter volume number.")
        volumeInput = int(input("Volume: "))
        print("Please enter chapter number.")
        chapterInput = int(input("Chapter: "))
        RenameChapterPages(chapterInput, volumeInput, filePath)
        return
    
    # Change Directory Path
    elif UserInput == 4:
        oldPath = filePath
        print(f"{CONSOLE} Current directory path: {oldPath}")
        newPath = GetDirectoryPath()
        filePath = newPath
        print(f"{CONSOLE} Directory path changed to: {filePath}")
        return
    ###############################################################

# Get Directory Path
def GetDirectoryPath():
    print("")
    print("Please enter directory path.")
    dirPath = input("Directory Path: ")
    return dirPath


def Main():
    global powerOn
    global filePath
    filePath = GetDirectoryPath()
    # Select Menu Options
    while powerOn:
        print("")
        print("==============================")
        print("Current Directory Path:", filePath)
        print("===== Manga Manager Menu =====")
        print("Select Your Option:")
        print("1. Add Chapter  2. Add Volume")
        print("3. Rename Chapter pages  4. Change Directory Path")
        print("5. Exit")
        userInput = int(input())

        # Checks input
        if userInput in [1, 2, 3, 4]:
            ValidateInput(userInput)
        elif userInput == 5:
            powerOn = False
            print(f"{CONSOLE} Exiting Program...")
        else:
            print(f"{CONSOLE} Error: Invalid option!")

if __name__ == "__main__":
    Main()
