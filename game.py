import random

def game():
    print("🎯 به بازی حدس عدد خوش آمدید!")
    print("من یک عدد بین 1 تا 100 انتخاب کردم. می‌تونی حدس بزنی؟")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("حدس شما: "))
            attempts += 1

            if guess < 1 or guess > 100:
                print("لطفاً عددی بین 1 تا 100 وارد کن.")
                continue

            if guess < secret_number:
                print("❌ برو بالا! عدد بزرگتره.")
            elif guess > secret_number:
                print("❌ برو پایین! عدد کوچیکتره.")
            else:
                print(f"✅ آفرین! عدد رو در {attempts} تلاش درست حدس زدی!")
                break

        except ValueError:
            print("لطفاً یک عدد معتبر وارد کن.")

if __name__ == "__main__":
    game()
