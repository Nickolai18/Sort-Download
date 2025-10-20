import os
import shutil
# print(os.listdir("C:/Users/user/Downloads"))
baseDir = "C:/Users/user/Downloads/"
docDir = "C:/Users/user/Documents/"
imgDir = "C:/Users/user/Pictures/"

listFiles = os.listdir(baseDir)

imageFilesFormat = (".jpg",".jpeg",".png",".svg",".gif")
textFilesFormat = (".txt",".pdf",".doc",".docx",".xlsx")
filesFormat = [imageFilesFormat, textFilesFormat]

# def addFiles(name, format, dir, ):
#     if

for i in listFiles:
    nameF,formatF = os.path.splitext(i)
    for ii in filesFormat:
        for iii in ii:
            if formatF == iii:
                if ii == imageFilesFormat:
                    pathToDir = baseDir + nameF + formatF
                    shutil.move(pathToDir, imgDir)
                elif ii == textFilesFormat:
                    pathToDir = baseDir + nameF + formatF
                    shutil.move(pathToDir, docDir)
    print(formatF)