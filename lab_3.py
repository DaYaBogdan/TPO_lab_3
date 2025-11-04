class TTasks:
    def matrixMethod(matrix : list) -> int:
        counter = len(matrix)
        for i in matrix:
            for j in i:
                if not j or j == 0:
                    counter -= 1
                    break
        return counter

    def stringMethod(string : str) -> list:
        pluses = 0
        stars = 0

        for i in string:
            if i == "+":
                pluses += 1
            elif i == "*":
                stars += 1

        return [pluses, stars]

    def fileMethod(fileRoot : str, target : str) -> list:
        
        listOfStrings = []

        with open(fileRoot, 'r', encoding='utf-8') as file:
            for line in file:
                if line.find(target) > -1:
                    listOfStrings.append(line)
        
        return listOfStrings

class TTasksTest(TTasks):
    
    def test(self):

        errorLog = ""

        errors = TTasksTest.__matrixTestMethod()
        errorLog += "Matrix Tests error on lines: " + "none" + "\n" if errors == "" else "Matrix Tests error on lines: " + errors + "\n"
        
        errors = TTasksTest.__stringTestMethod()
        errorLog += "String Tests error on lines: " + "none" + "\n" if errors == "" else "String Tests error on lines: " + errors + "\n"

        errors = TTasksTest.__fileTestMethod()
        errorLog += "File Tests error in files: " + "none" + "\n" if errors == "" else "File Tests error in files: " + errors + "\n"
        
        print(errorLog)
        
        with open('log.txt', 'w', encoding='utf-8') as file:
            file.write(errorLog)    
        
    def __matrixCompare(matrixToCompare : list) -> str:
        
        j = 0
        errorCode = ""
        
        with open("Matrix solution.txt", "r", encoding="utf-8") as file:
            for line in file:
                line = int(line[:-1]) if line[:-1].isdigit() else line[:-1]

                if j >= len(matrixToCompare):
                    errorCode = -1
                    break
                if matrixToCompare[j] != line:
                    errorCode += str(j + 1) + " "
                j += 1
        
        return errorCode
    
    def __matrixTestMethod() -> str:

        matrix = []
        solutionMatrix = []

        with open("Matrix tests.txt", "r", encoding="utf-8") as file:
            for line in file:

                if line.find("-") == -1:
                    line = line[:-1]
                    line = line.split(" ")
                    line = [int(i) if i.isdigit() else i for i in line]
                    matrix.append(line)
                else:
                    solutionMatrix.append(TTasks.matrixMethod(matrix))
                    matrix = [] 

        return TTasksTest.__matrixCompare(solutionMatrix)
    
    def __stringCompare(results : list) -> str:
        
        j = 0
        errorCode = ""
        
        with open("String solution.txt", "r", encoding="utf-8") as file:
            for line in file:
                line = line[:-1]
                line = line.split(" ")
                line = [int(i) if i.isdigit() else i for i in line]
                
                if j >= len(results):
                    errorCode = -1
                    break
                if results[j] != line:
                    errorCode += str(j + 1) + " "
                j += 1
            
        return errorCode
    
    def __stringTestMethod() -> str:

        solutionMatrix = []
        with open("String tests.txt", "r", encoding="utf-8") as file:
            for line in file:
                solutionMatrix.append(TTasks.stringMethod(line[:-1]))

        return TTasksTest.__stringCompare(solutionMatrix)

    def __fileCompare(solutionRoot : str, results : list) -> str:
        
        matrix = []
        
        with open(solutionRoot, "r", encoding="utf-8") as file:
            for line in file:
                line = line[:-1]
                line = line.split("_")
                line = [int(i) if i.isdigit() else i for i in line]
                matrix.append(line)
            
        return matrix == results 
        
    def __fileTestMethod() -> str:
        errorCode = ""

        for i in range(3):
            if TTasksTest.__fileCompare(f"File solution {i + 1}.txt", TTasks.fileMethod(f"File test {i + 1}.txt", "break")):
                errorCode += str(i + 1) + " "

        return errorCode

if __name__ == "__main__":  
    TTasksTest().test()