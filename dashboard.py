import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from processment import brazilian_market_analysis

#Run NLP analysis and extract job dataset and skill counters
df, count_skills = brazilian_market_analysis()

#Convert top 10 overall skills into a Pandas DataFrame for visualization
df_skills = pd.DataFrame(count_skills.most_common(10), columns=["Skill", "Frequency"])

#Validate if dataset contains matches before plotting
if df_skills.empty:
    print("\nWarning: No skills were found to plot. Please verify your dataset.")

else:
    #Set Seaborn theme and canvas figure size
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.figure(figsize=(10, 6))

    #Generate horizontal bar plot using the Viridis color palette
    ax = sns.barplot(x="Frequency", y="Skill", data=df_skills, palette="viridis")

    #Chart titles and axis labels
    plt.title("Top 10 required competencies for chemical engineers in Brazil", fontsize=14, fontweight="bold", pad=15)
    plt.xlabel("Number of positions mentioned", fontsize=12)
    plt.ylabel("", fontsize=12)

    #Annotate exact frequency values on top of each bar
    for p in ax.patches:
        width = p.get_width()
        ax.annotate(f"{int(width)}",
                    (width + 0.3, p.get_y() + p.get_height() / 2.),
                    ha='center', va='center', fontsize=11, color='black',
                    xytext=(5, 0), textcoords='offset points')

    #Adjust layout padding and save figure at 300 DPI resolution
    plt.tight_layout()
    plt.savefig("top_skills_positions.png", dpi=300)
    print("Graph saved as 'top_skills_positions.png'!")

    #Display plot
    plt.show()