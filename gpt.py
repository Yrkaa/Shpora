import g4f

# Взаимодействие с Yarach: curl https://yarach.ru/bgcls-26-m/get-llm.php?text={запрос}

def chat_with_memory():
    history = []
    print("Привет! Я твой AI-ассистент с памятью. Напиши 'выход' чтобы закончить.")
    
    while True:
        user_input = input("Ты: ")
        
        if user_input.lower() in ['выход', 'exit', 'quit']:
            print("До свидания!")
            break
        
        history.append({"role": "user", "content": user_input})
        
        try:
            response = g4f.ChatCompletion.create(
                model="gpt-4",
                messages=history,
                stream=False
            )
            
            print(f"Ассистент: {response}")
            history.append({"role": "assistant", "content": response})
            
        except Exception as e:
            print(f"Произошла ошибка: {e}")
            history.pop()  # Удаляем последний ввод пользователя при ошибке

if __name__ == "__main__":
    chat_with_memory()