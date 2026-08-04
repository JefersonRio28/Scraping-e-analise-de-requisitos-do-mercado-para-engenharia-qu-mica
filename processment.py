import pandas as pd
import re
from collections import Counter

#Domain-specific dictionary mapping skills to market categories (English and portuguese terms)
skills_map = {
    "Software e Simulação": [
        "aspen", "aspen hysys", "aspen plus", "comsol", "ansys", "cfd", 
        "matlab", "python", "autocad", "aveva", "chemcad", "dwsim", "excel", "power bi"
    ],
    "Engenharia de Processos": [
        "p&id", "pfd", "balanço de massa", "balanco de massa", "mass balance", 
        "balanço de energia", "balanco de energia", "energy balance",
        "scale-up", "termodinâmica", "termodinamica", "cinética", "cinetica", 
        "hidrólise", "hidrolise", "alta pressão", "alta pressao", "destilação", 
        "destilacao", "separação", "separacao", "reatores", "trocadores de calor",
        "processos", "química", "quimica", "produção", "producao", "operacao", "operação"
    ],
    "Segurança e Normas": [
        "hazop", "reach", "gmp", "iso 9001", "iso 14001", "marcação ce", 
        "segurança de processo", "seguranca de processo", "nr-13", "nr13", "psm", "nrb", "iso"
    ],
    "Gestão e Qualidade": [
        "lean", "six sigma", "5s", "kaizen", "gestão de projetos", "gestao de projetos", 
        "melhoria continua", "melhoria contínua", "qualidade"
    ],
    "Idiomas Exigidos": [
        "inglês", "ingles", "english", "espanhol", "spanish", "alemão", "alemao"
    ]
}

def skills_extraction(text):
    """
    Scans a given text string for matching technical keywords using regex boundary matching.
    
    Parameters:
    - text (str): Raw text string from job titles/descriptions.
    
    Returns:
    - list: Tuples containing (Category, Upper_Case_Skill).
    """
    #Extracts matches based on predefined skills dictionary.
    text = text.lower()
    found = []

    #Search for predefined skills across categories
    for category, skills_list in skills_map.items():
        for skill in skills_list:
            #Use word boundaries (\b) to match exact technical terms
            if re.search(rf"\b{re.escape(skill)}\b", text):
                found.append((category, skill.upper()))

    return found

def brazilian_market_analysis():
    """
    Reads scraped dataset, extracts skills, and prints percentage distribution per category.
    
    Returns:
    - tuple: (DataFrame, Counter object with overall skill counts)
    """
    try:
        #Load dataset; keep_default_na=False prevents empty strings from turning into NaN
        df = pd.read_csv("ChemEng_positions_br.csv", keep_default_na=False)
    except FileNotFoundError:
        print("Error: 'ChemEng_positions_br.csv' not found. Please run the scraper first.")
        return pd.DataFrame(), Counter()
    except Exception as e:
        print(f"Error reading CSV file: {e}")
        return pd.DataFrame(), Counter()

    all_competencies = []

    #Iterate through DataFrame rows and extract keywords from combined text
    for _, row in df.iterrows():
        #Combine title and description to maximize keyword matches
        combined_text = f"{row.get('title', '')} {row.get('summary_description', '')}"
        matches = skills_extraction(combined_text)
        all_competencies.extend(matches)

    #Convert matches to DataFrame
    df_comp = pd.DataFrame(all_competencies, columns=["Category", "Skill"])

    if df_comp.empty:
        print("The skill map set had no correspondencies")
    else:
        print("Top required competencies for chemical engineers in Brazil")
        #Print breakdown for each category
        for cat in skills_map.keys():
            print(f"\n - {cat.upper()}:")
            sub_df = df_comp[df_comp["Category"] == cat]
            iterations = Counter(sub_df["Skill"])
            for skill, count in iterations.most_common(5):
                pct = (count / len(df)) * 100 if len(df) > 0 else 0
                print(f"• {skill}: found in {count} positions ({pct:.1f}%)")

    #Count overall frequency across all categories
    overall_skills_count = Counter(df_comp["Skill"])
    return df, overall_skills_count

if __name__ == "__main__":
    brazilian_market_analysis()