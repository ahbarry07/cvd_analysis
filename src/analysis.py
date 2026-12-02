
# ----------------------------------------------------- Map Analysis -------------------------------------------------------

death_map_analysis = """### Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The choropleth map highlights a consistent geographical pattern in cardiovascular disease mortality across EU countries. Eastern European countries generally record higher mortality rates than Western and Southern European countries.</p>
<p style='text-align: justify; font-size: 20px;'>This pattern remains visible across different years, age groups, and sexes, suggesting that geographical disparities are not limited to a specific population group or period.<br>Bulgaria, Romania, Latvia, and Lithuania, Hungary frequently show higher mortality rates, while countries such as France, Spain, Portugal, and Italy tend to record lower rates.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, the results highlight persistent differences in cardiovascular mortality across the European Union and emphasize the importance of considering geographical and demographic factors when analysing cardiovascular health.</p>"""

prevalence_map_analysis = """### Key Findings & Interpretation

"""

incidence_map_analysis = """### Key Findings & Interpretation

"""


MAP_ANALYSIS = {
    'Deaths': death_map_analysis,
    'Prevalence': prevalence_map_analysis,
    'Incidence': incidence_map_analysis
}

#---------------------------------------------------- Lollipop Analysis ------------------------------------------------------------

# Pour l'indicateur death
# pour l'indicateur deaths pour all-ages et metric rate, on constate que les femmes ont un taux de mortalité plus elevé que les hommes dans les pays de l'ue avec un
# grand ecart par contre en bulgarie l'ecart est faible, mais pour le chypre, l'irlande, les hommes ont un taux de mortalite plus eleve et aussi au danmark de 
# 2013 a 2015 les femmes ont un taux plus eleves avec un faible ecart mais a partir de 2016 les hommes enregistres un taux de mortalite plus eleves avec un grand 
# ecart. 

# pour le deaths et age-standardized, 15-49 years et 50-69 years, les hommes enregistres un taux(rate) de mortalite plus eleve que les femmes avec un important
# ecart pour tous les pays de l'UE.

# pour deaths et +70 years:
# austria: de 2013 a 2018 les femmes enregistres un taux de mortalites plus eleve que les hommes mais a partir de 2019 on observe le phenomene contraire.
# Netherlands(2013-2019) taux femmes plus eleves avec faible ecart, 2020-2023, taux homme plus eleve avec faible ecart
# bulgaria,  Czechia, danmark, estonie, fineland, germany(2015-2023), hungarie, irland, latvia, lithuani, poland, roumanie, slovaquie : hommes grand ecart
# france   : homme faible ecart

# grece, slovenie: femme grand ecart
# italy : femme faible ecart

death_lollipop_analysis = """### Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The comparison of cardiovascular mortality rates reveals clear differences between men and women across EU countries, with patterns varying according to age group and over time.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>All ages:</b> In most EU countries, women generally show higher mortality rates than men, often with a noticeable gap. Bulgaria is an exception, with only a small difference between the sexes. However, Cyprus and Ireland show higher rates among men. Denmark also shows a change over time: women had slightly higher rates between 2013 and 2015, but from 2016 onwards, men recorded higher rates, with a wider gap.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age-standardized, 15–49 and 50–69 years:</b> Men consistently have higher cardiovascular mortality rates than women across all EU countries, with substantial differences between the sexes.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age group 70+:</b> The pattern varies considerably between countries. Men have higher mortality rates, with a large gap, in Bulgaria, Czechia, Denmark, Estonia, Finland, Germany (from 2015 onwards), Hungary, Ireland, Latvia, Lithuania, Poland, Romania, and Slovakia. In France, the difference also favours higher male rates, but the gap is smaller.</p>
<p style='text-align: justify; font-size: 20px;'>In contrast, women show higher rates in Greece and Slovenia, with a substantial gap, and in Italy, with a smaller difference.</p>
<p style='text-align: justify; font-size: 20px;'>Some countries also show changes over time. In Austria, women had higher rates from 2013 to 2018, but men overtook them from 2019 onwards. A similar shift occurred in the Netherlands: women had slightly higher rates between 2013 and 2019, while men recorded slightly higher rates from 2020 to 2023.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, these findings show that sex differences in cardiovascular mortality are not uniform across the EU. They vary substantially depending on age group, country, and period.</p>"""


# Pour l'indicateur Prevalence
# - All age: les hommes enregistres un taux(rate) de prevalence plus important que les femmes avec un ecart importatnt dans tous les pays de l'ue ce qui veut dire 
# que les hommes ont plus la maladies que les femmes mais en estonie, latvia, lithuanie ou les femmes ont un taux de prevalence plus eleves avec un important ecart
# en fonction du temps 
# - age-standardized, 15-49 years, 50-69 years et 70+ years: les hommes ont un taux de prevalence plus eleves que les femmes dans tous les pays de l'ue avec un ecart tres important en fonction des annees 

prevalence_lollipop_analysis = """### Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The comparison of cardiovascular disease prevalence rates reveals clear differences between men and women across EU countries. These differences remain visible throughout the 2013–2023 period.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>All ages:</b> Men generally have higher prevalence rates than women across most EU countries, with a considerable gap between the sexes. However, the opposite pattern is observed in Estonia, Latvia, and Lithuania, where women show higher prevalence rates, also with a substantial difference.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age-standardized, 15–49, 50–69 and 70+ years:</b> Men consistently show higher prevalence rates than women across all EU countries, with a substantial gap between the sexes. This pattern remains relatively consistent throughout the period.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, the findings highlight clear sex differences in cardiovascular disease prevalence across the EU. While men generally have higher prevalence rates, Estonia, Latvia, and Lithuania show a different pattern when considering all age groups.</p>"""


# Pour l'incidence
# - All age: les hommes enregistres un taux d'incidences plus eleves que les femmes 
# sauf Estonie, ou les femmes ont un taux d'incidence plus eleves de 2013 a 2021 avec un gap de 20.5 a 0.9 et a partir de 2022 les hommes ont un taux plus eleves
# latvia de 2013-2016 les hommes ont un taux plus eleves avec un  gap(42.3-8.6) mais a partir de 2017 les femmes enregistrent un taux d'incidence plus eleves avec un gap
# qui augemente au fur du temps(8.6 - 62.0)
# Lithuani hommes plus eleves mais le gap qui dimunie au fur du temps de 140.1 en 2013 a 3.2 en 2023 
# - Age standardized, 15-49 years, 50-69 years et 70+ years: les hommes enregistrent un taux plus eleves que les femmes dans tous les pays de l'ue.

incidence_lollipop_analysis = """### Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The comparison of cardiovascular disease incidence rates shows that men generally have higher rates than women across EU countries. However, some differences and changes over time can be observed in the Baltic countries.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>All ages:</b> Men generally record higher incidence rates than women. Estonia is an exception, where women had higher rates between 2013 and 2021, although the gap gradually narrowed. From 2022 onwards, men recorded higher rates. In Latvia, men had higher rates between 2013 and 2016, but women overtook them in 2017, with the difference increasing over time. In Lithuania, men consistently recorded higher rates, although the gap between the sexes decreased considerably between 2013 and 2023.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age-standardized, 15–49, 50–69 and 70+ years:</b> Men consistently show higher incidence rates than women across all EU countries, regardless of the age group. This pattern remains visible throughout the 2013–2023 period.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, men generally have higher cardiovascular disease incidence rates than women across the EU. However, Estonia, Latvia, and Lithuania show different patterns over time, particularly when considering all age groups.</p>"""


LOLLIPOP_ANALYSIS = {
    'Deaths': death_lollipop_analysis,
    'Prevalence': prevalence_lollipop_analysis,
    'Incidence': incidence_lollipop_analysis
}

# ------------------------------------------------------ Treemap analysis ------------------------------------------

death_trm_analysis = """### Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'><strong>Dominance of Ischemic Heart Disease and Stroke:</strong><em>Ischemic heart disease</em> represents the largest share of cardiovascular mortality among EU, followed closely by <em>Stroke</em> and <em>Hypertensive heart disease</em>. Other conditions, such as <em>Atrial fibrillation and flutter</em> and <em>Lower extremity peripheral arterial disease</em>, account for a significantly smaller proportion of total deaths.</p>
<p style='text-align: justify; font-size: 20px;'><strong>Sharp East–West Geographical Divide:</strong> The treemap reveals substantial regional disparities across the European Union. Central and Eastern European nations most notably <strong>Lithuania, Hungary, Latvia, Slovakia, Romania, and Bulgaria</strong>exhibit the highest mortality rates (indicated by the largest surface areas and darkest red shading, in Lithuania for ischemic heart disease).</p>
<p style='text-align: justify; font-size: 20px;'><strong>Lower Mortality Burden in Western and Southern Europe:</strong> Conversely, Western and Southern European countries such as <strong>France, Spain, the Netherlands, Portugal, and Italy</strong> consistently display much smaller blocks and lighter shading, reflecting lower cardiovascular death rates.</p>
"""





TREEMAP_ANALYSIS = {
    'Deaths': death_trm_analysis
}




