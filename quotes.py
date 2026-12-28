quotes = [ 
    "Talk is cheap. Show me the code.",
    "First, solve the problem. Then, write the code.", 
]

def show():
    for i, q in enumerate(quotes, 1):
        print(f"{i}. {q}")
        
if __name__ == "__main__":
    show()