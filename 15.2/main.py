import tkinter as tk
import requests


def translate(text):
    """Переводит текст через MyMemory с правильным кодированием."""
    try:
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": text, "langpair": "en|ru"},
            timeout=5
        )
        data = response.json()
        # Проверяем, что API вернуло успешный статус
        if data.get("responseStatus") == 200:
            return data["responseData"]["translatedText"]
        else:
            return f"[Ошибка API] {text}"
    except Exception as e:
        print("Ошибка перевода:", e)
        return f"[Нет связи] {text}"


def get_two_facts():
    try:
        facts = []
        for _ in range(2):
            r = requests.get(
                "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en",
                timeout=5
            )
            fact_en = r.json()["text"]
            facts.append(translate(fact_en))

        msg.config(
            text=f"📜 Факт 1:\n{facts[0]}\n\n📜 Факт 2:\n{facts[1]}",
            fg="#1565C0"
        )
    except Exception:
        msg.config(text="Ошибка соединения с сервером фактов!", fg="#C62828")


root = tk.Tk()
root.title("Два случайных факта")
root.geometry("480x380")
root.configure(bg="#E3F2FD")

tk.Label(root, text="🧠 Удивительные факты", font=("Arial", 18, "bold"),
         bg="#E3F2FD", fg="#1565C0").pack(pady=20)

tk.Button(root, text="Показать два факта", font=("Arial", 13, "bold"),
          bg="#1976D2", fg="white", relief="flat", padx=15, pady=8,
          cursor="hand2", command=get_two_facts).pack()

msg = tk.Label(root, text="", font=("Arial", 11), bg="#E3F2FD",
               fg="#1565C0", wraplength=420, justify="left")
msg.pack(pady=20, padx=20)

root.mainloop()