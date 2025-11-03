
import os  
from openai import OpenAI  
client = OpenAI(
    api_key="sk-3cc98c9319ea4d4ea9adb396ee094fac",  
    base_url="https://api.deepseek.com/v1"  
)

def ask_ai(question):
    """Post A Question"""
    try:

        print("AI...is thinking...")
        
        response = client.chat.completions.create(
            model="deepseek-chat",  
            messages=[
                {"role": "system", "content": "You are a helpful assistant"},  
                {"role": "user", "content": question},  
            ],
            stream=False  
        )
        
        answer = response.choices[0].message.content

        print(f"\nAI-to-provide-an-answer:")
        print("-" * 30) 
        print(answer) 
        print("-" * 30)  
        
    except Exception as e:
      
        print(f"Error: {str(e)}")

def main():
    """Main Page"""
    
    print("Enter 'quit' or 'exit' ti quit.")
    print("-" * 40) 

    while True:
        try:
      
            user_input = input("\nYou: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Bye！")  
                break  
                
            if not user_input:
                print("Enter Your Question")  
                continue  
            
            ask_ai(user_input)
            
        except KeyboardInterrupt:
         
            print("\n\nthe program is being terminated!")
            break  
        except EOFError:
          
            print("\n\nEnd")
            break  

if __name__ == "__main__":
    main() 