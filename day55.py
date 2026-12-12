print("🎯 MAHA QUIZ GAME - Neenga Genius-a?")
print("--------------------------------------")

score = 0

print("\nQ1: Python-a kandupudichathu yaaru?")
print("a) Elon Musk")
print("b) Guido van Rossum")
print("c) Bill Gates")
ans1 = input("Un answer (a/b/c): ").lower()

if ans1 == "b":
    print("✅ Correct! Semma!")
    score = score + 1
else:
    print("❌ Wrong! Correct answer: b) Guido van Rossum")

print("\nQ2: Tamil Nadu oda capital enna?")
print("a) Madurai")
print("b) Coimbatore")
print("c) Chennai")
ans2 = input("Un answer (a/b/c): ").lower()

if ans2 == "c":
    print("✅ Correct! Vera level!")
    score = score + 1
else:
    print("❌ Wrong! Correct answer: c) Chennai")

print("\nQ3: 5 + 5 * 2 = ?")
print("a) 20")
print("b) 15")
print("c) 10")
ans3 = input("Un answer (a/b/c): ").lower()

if ans3 == "b":
    print("✅ Correct! Maths puli!")
    score = score + 1
else:
    print("❌ Wrong! Correct answer: b) 15")

print(f"\n🏆 GAME OVER! Un score: {score}/3")

if score == 3:
    print("🎉 WOW! Full marks! Neenga than topper!")
elif score == 2:
    print("😎 Super! Konjam than miss!")
elif score == 1:
    print("🙂 Paravala! Next time full marks!")
else:
    print("😅 Ayyo! Google pannama next time try pannu!")
