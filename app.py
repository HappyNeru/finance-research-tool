import streamlit as st
import anthropic

client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])

st.title("Finance Research Brief Generator")
st.write("Professionelle Unternehmensanalyse powered by Claude")

unternehmen = st.text_input("Unternehmen eingeben:")
level = st.selectbox("Analyse-Tiefe:", ["junior", "senior", "expert"])

if st.button("Analyse starten"):
    if unternehmen:
        with st.spinner(f"Analysiere {unternehmen}..."):
            
            prompt = f"""
<rolle>Du bist ein {level} Finanzanalyst.</rolle>

<aufgabe>
Erstelle eine kompakte Investmentanalyse für {unternehmen}.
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
            nachricht = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt}]
            )
            
            st.markdown(nachricht.content[0].text)
    else:
        st.warning("Bitte ein Unternehmen eingeben.")
