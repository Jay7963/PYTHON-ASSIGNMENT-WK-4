# Assignment Week 4

try:
    
    filename = input("Enter the filename to read: ").strip()

    
    with open(filename, "r") as file:
        counting = file.read()

    
    catch = len(counting.split())   
    juu = counting.upper()          

    
    with open("output.txt", "w") as file:
        file.write(juu)
        file.write(f"The word count is :{catch}")

    print("✅ File 'output.txt' created successfully")


except :
    print(" Error: The file does not exist")

