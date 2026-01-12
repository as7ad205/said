def gretuse(name:str):
    print(f" welcome,{name}, to python")
def main():
     name=input("what is your name:").strip()
     if name:
            gretuse(name)
     else:
            print("input your name")
if __name__=="__main__":
  main()