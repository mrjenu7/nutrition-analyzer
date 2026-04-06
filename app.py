from llm_service import analyze_nutrition

print("🥗 AI Nutrition Analyzer")

while True:

    food = input("\nEnter food (or 'exit'): ")

    if food.lower() == "exit":
        break

    result = analyze_nutrition(food)

    print("\n📊 Nutrition Analysis:\n")
    print(result)