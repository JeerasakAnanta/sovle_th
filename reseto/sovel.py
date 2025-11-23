
	
def sovle(i:int, r:int) ->int:
    PI = 3.14159265358979323846
    return PI*r*r, 2*r*r
    

if __name__ == "__main__":
    input_line = input()
    a, b = map(int, input_line.split())
    print(sovle(a, b))
    # print(sovle(7,8))
    