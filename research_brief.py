import anthropic

client = anthropic.Anthropic()

def erstelle_analyse(unternehmen, analyst_level="senior"):
    
    if analyst_level == "junior":
        intro = f"Erstelle eine einfache Unternehmensanalyse für {unternehmen}"
    elif analyst_level == "senior":
        intro = f"Erstelle eine fortgeschrittene Unternehmensanalyse für {unternehmen}"
    else:
        intro = f"Erstelle eine Unternehmensanalyse auf höchstem Niveau für {unternehmen}"

    prompt = f"""
<rolle>Du bist ein {analyst_level} Finanzanalyst.</rolle>

<aufgabe>
{intro}.
Bei Unsicherheit: explizit kennzeichnen, nicht raten.
</aufgabe>

<format>
1. Geschäftsmodell (2 Sätze)
2. Aktuelle Lage (3 Bullets)
3. Top 3 Chancen
4. Top 3 Risiken
5. Fazit (1 Satz)
</format>
"""
    
    print(f"\nAnalysiere {unternehmen}...\n")
    
    nachricht = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    return nachricht.content[0].text

# Hauptprogramm
print("=== Finance Research Brief Generator ===")
unternehmen = input("Welches Unternehmen analysieren? ")
level = input("Analyst-Level (junior/senior/expert): ")

ergebnis = erstelle_analyse(unternehmen, level)
print("\n--- Analyse ---")
print(ergebnis)