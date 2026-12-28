


# ----------------------------------------------------- Map Analysis -------------------------------------------------------

death_map_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The choropleth map highlights a consistent geographical pattern in cardiovascular disease mortality across EU countries. Eastern European countries generally record higher mortality rates than Western and Southern European countries.</p>
<p style='text-align: justify; font-size: 20px;'>This pattern remains visible across different years, age groups, and sexes, suggesting that geographical disparities are not limited to a specific population group or period.<br>Bulgaria, Romania, Latvia, and Lithuania, Hungary frequently show higher mortality rates, while countries such as France, Spain, Portugal, and Italy tend to record lower rates.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, the results highlight persistent differences in cardiovascular mortality across the European Union and emphasize the importance of considering geographical and demographic factors when analysing cardiovascular health.</p>"""


prevalence_map_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>France records the highest prevalence rate in all the age groups shown. Lithuania, Bulgaria and Germany also rank high in most of them. Lower rates are observed in countries such as Cyprus, Ireland, Denmark and Slovenia.</p>
<p style='text-align: justify; font-size: 20px;'>After age standardisation, Germany moves further from the highest value, which suggests that population ageing partly explains its high overall rate.</p>
<p style='text-align: justify; font-size: 20px;'>A high prevalence does not necessarily indicate high mortality. It may also reflect better diagnosis and longer survival.</p>
"""

incidence_map_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>Germany, Austria, Lithuania, Latvia and Bulgaria are among the countries with the highest incidence rates. Bulgaria ranks first among adults aged 15–49, while Lithuania leads among those aged 70 years and over. Denmark and France are consistently among the lowest.</p>
<p style='text-align: justify; font-size: 20px;'>Italy has one of the highest rates for all ages, but it moves slightly down after age standardisation. This suggests that population ageing partly explains its high overall rate.</p>
<p style='text-align: justify; font-size: 20px;'>France shows a high prevalence but a low incidence. This may reflect longer survival with the disease, although these maps cannot confirm this explanation.</p>
"""

resume = """## Overall Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The results show clear differences in cardiovascular disease burden across European Union countries. Eastern European countries, particularly Bulgaria, Romania, Latvia and Lithuania, generally have higher mortality rates, while France, Spain, Portugal and Italy tend to record lower rates.</p>
<p style='text-align: justify; font-size: 20px;'>For prevalence, France stands out with high rates across all age groups. Germany, Lithuania and Bulgaria also show high levels in several age groups. However, the geographical pattern is less clear than for mortality, especially among older people.</p>
<p style='text-align: justify; font-size: 20px;'>Regarding incidence, Germany, Austria, Lithuania, Latvia and Bulgaria are among the countries with the highest rates, while Denmark and France generally report lower rates. Some differences between crude and age-standardised rates, particularly in Germany and Italy, suggest that population age structure partly influences the results.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, the maps show that cardiovascular disease patterns vary across countries and age groups. They also highlight that high prevalence does not always go together with high mortality or incidence. These differences underline the importance of considering mortality, prevalence and incidence separately when studying cardiovascular health in the European Union.</p>"""


MAP_ANALYSIS = {
    'Deaths': death_map_analysis,
    'Prevalence': prevalence_map_analysis,
    'Incidence': incidence_map_analysis,
    'Resume': resume,
}

#---------------------------------------------------- Lollipop Analysis ------------------------------------------------------------


death_lollipop_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The comparison of cardiovascular mortality rates reveals clear differences between men and women across EU countries, with patterns varying according to age group and over time.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>All ages:</b> In most EU countries, women generally show higher mortality rates than men, often with a noticeable gap. Bulgaria is an exception, with only a small difference between the sexes. However, Cyprus and Ireland show higher rates among men. Denmark also shows a change over time: women had slightly higher rates between 2013 and 2015, but from 2016 onwards, men recorded higher rates, with a wider gap.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age-standardized, 15–49 and 50–69 years:</b> Men consistently have higher cardiovascular mortality rates than women across all EU countries, with substantial differences between the sexes.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age group 70+:</b> The pattern varies considerably between countries. Men have higher mortality rates, with a large gap, in Bulgaria, Czechia, Denmark, Estonia, Finland, Germany (from 2015 onwards), Hungary, Ireland, Latvia, Lithuania, Poland, Romania, and Slovakia. In France, the difference also favours higher male rates, but the gap is smaller.</p>
<p style='text-align: justify; font-size: 20px;'>In contrast, women show higher rates in Greece and Slovenia, with a substantial gap, and in Italy, with a smaller difference.</p>
<p style='text-align: justify; font-size: 20px;'>Some countries also show changes over time. In Austria, women had higher rates from 2013 to 2018, but men overtook them from 2019 onwards. A similar shift occurred in the Netherlands: women had slightly higher rates between 2013 and 2019, while men recorded slightly higher rates from 2020 to 2023.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, these findings show that sex differences in cardiovascular mortality are not uniform across the EU. They vary substantially depending on age group, country, and period.</p>"""



prevalence_lollipop_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The comparison of cardiovascular disease prevalence rates reveals clear differences between men and women across EU countries. These differences remain visible throughout the 2013–2023 period.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>All ages:</b> Men generally have higher prevalence rates than women across most EU countries, with a considerable gap between the sexes. However, the opposite pattern is observed in Estonia, Latvia, and Lithuania, where women show higher prevalence rates, also with a substantial difference.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age-standardized, 15–49, 50–69 and 70+ years:</b> Men consistently show higher prevalence rates than women across all EU countries, with a substantial gap between the sexes. This pattern remains relatively consistent throughout the period.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, the findings highlight clear sex differences in cardiovascular disease prevalence across the EU. While men generally have higher prevalence rates, Estonia, Latvia, and Lithuania show a different pattern when considering all age groups.</p>"""


incidence_lollipop_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>The comparison of cardiovascular disease incidence rates shows that men generally have higher rates than women across EU countries. However, some differences and changes over time can be observed in the Baltic countries.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>All ages:</b> Men generally record higher incidence rates than women. Estonia is an exception, where women had higher rates between 2013 and 2021, although the gap gradually narrowed. From 2022 onwards, men recorded higher rates. In Latvia, men had higher rates between 2013 and 2016, but women overtook them in 2017, with the difference increasing over time. In Lithuania, men consistently recorded higher rates, although the gap between the sexes decreased considerably between 2013 and 2023.</p>
<p style='text-align: justify; font-size: 20px;'><b style='text-decoration: underline'>Age-standardized, 15–49, 50–69 and 70+ years:</b> Men consistently show higher incidence rates than women across all EU countries, regardless of the age group. This pattern remains visible throughout the 2013–2023 period.</p>
<p style='text-align: justify; font-size: 20px;'>Overall, men generally have higher cardiovascular disease incidence rates than women across the EU. However, Estonia, Latvia, and Lithuania show different patterns over time, particularly when considering all age groups.</p>"""


LOLLIPOP_ANALYSIS = {
    'Deaths': death_lollipop_analysis,
    'Prevalence': prevalence_lollipop_analysis,
    'Incidence': incidence_lollipop_analysis
}

###################### Part 2 ################################
# ------------------------------------------------------ Treemap analysis ------------------------------------------

death_trm_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>Dominance of ischemic heart disease and stroke. Ischemic heart disease accounts for the largest number of deaths among the five conditions, followed by stroke and hypertensive heart disease. Atrial fibrillation and flutter contributes fewer deaths, while lower extremity peripheral arterial disease accounts for the smallest share.</p>
<p style='text-align: justify; font-size: 20px;'>Concentration in populous countries. Germany records the highest number of ischemic heart disease deaths, followed by countries such as Poland, Italy, Romania and France. Germany and Italy are also prominent for stroke and hypertensive heart disease. These figures reflect population size and age structure, and should not be interpreted as differences in individual risk.</p>
<p style='text-align: justify; font-size: 20px;'>Differences by sex. The pattern varies by disease and country. In Germany, men account for more ischemic heart disease deaths than women. In contrast, women account for clearly more deaths from hypertensive heart disease in Italy and Germany.</p>
<p style='text-align: justify; font-size: 20px;'>The ranking of the main diseases is broadly similar across age groups, with ischemic heart disease and stroke ranking first and second. However, the distribution between sexes varies with age.</p>
"""

prevalence_trm_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>Dominance of ischemic heart disease and peripheral arterial disease. Across all ages, ischemic heart disease accounts for the largest number of prevalent cases, followed by lower extremity peripheral arterial disease. Atrial fibrillation and flutter and stroke rank next with similar volumes, while hypertensive heart disease accounts for the smallest share.</p>
<p style='text-align: justify; font-size: 20px;'>Concentration in populous countries. Germany records the highest number of prevalent cases for the main conditions, while Italy, France, Spain and Poland also account for substantial numbers. These figures reflect population size and age structure, and should not be interpreted as differences in individual risk.</p>
<p style='text-align: justify; font-size: 20px;'>Differences by sex. In the largest countries, men generally account for more cases of ischemic heart disease, particularly among adults aged 15–49. For peripheral arterial disease, women account for more cases across all ages and among those aged 70 years and over, whereas the distribution is more balanced in the 50–69 age group.</p>
<p style='text-align: justify; font-size: 20px;'>Differences by age. Ischemic heart disease ranks first among adults aged 15–49 and 50–69, with stroke ranking second in the younger group. Among those aged 70 years and over, peripheral arterial disease comes close to ischemic heart disease, and atrial fibrillation and flutter ranks ahead of stroke.</p>
"""


incidence_trm_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>Dominance of ischemic heart disease and peripheral arterial disease. Across all ages, ischemic heart disease accounts for the largest number of new cases, followed by lower extremity peripheral arterial disease. Stroke and atrial fibrillation and flutter contribute fewer new cases. Hypertensive heart disease does not appear in this comparison.</p>
<p style='text-align: justify; font-size: 20px;'>Concentration in populous countries. Germany generally records the highest number of new cases, while Italy, France, Poland and Spain also account for substantial numbers. These figures reflect population size and age structure, and should not be interpreted as differences in individual risk.</p>
<p style='text-align: justify; font-size: 20px;'>Differences by sex. In the largest countries, men generally account for more new cases of ischemic heart disease. In contrast, women account for more new cases of peripheral arterial disease, particularly at older ages.</p>
<p style='text-align: justify; font-size: 20px;'>Differences by age. Ischemic heart disease ranks first among adults aged 15–49 and 70 years and over, whereas peripheral arterial disease ranks first in the 50–69 age group. Among adults aged 15–49, stroke ranks second and the male predominance in ischemic heart disease is particularly pronounced.</p>
"""


TREEMAP_ANALYSIS = {
    'Deaths': death_trm_analysis,
    'Prevalence': prevalence_trm_analysis,
    'Incidence': incidence_trm_analysis
}

# -------------- Area Analysis ------------------
AREA_ANALYSIS = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>Deaths remain broadly stable. The five conditions account for about 1.4 million deaths per year, with a peak in 2015. Ischemic heart disease remains the leading cause, followed by stroke. Deaths from these two conditions declined slightly, whereas those from hypertensive heart disease and atrial fibrillation and flutter increased slightly.</p>
<p style='text-align: justify; font-size: 20px;'>Prevalence shows a moderate increase. The combined number of prevalent cases rose from about 54 million in 2013 to 56 million in 2023, mainly driven by peripheral arterial disease. Ischemic heart disease remains the most prevalent condition. Since one person may have several conditions, this total does not represent a number of patients.</p>
<p style='text-align: justify; font-size: 20px;'>Incidence changes in composition. The total number of new cases remains close to 4.5 million per year. New cases of ischemic heart disease declined from about 1.8 to 1.5 million, while those of peripheral arterial disease increased from about 1.2 to 1.4 million, bringing the two conditions close in 2023.</p>
<p style='text-align: justify; font-size: 20px;'>Interpretation. These figures are absolute numbers, which are influenced by population growth and ageing. They should not be interpreted as changes in individual risk.</p>
"""

# ----------------------- Bar plot Analysis ---------------------

death_bar_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>**Geographical differences.** Bulgaria has the highest death rates in all three age groups. Latvia, Romania, Hungary and Lithuania also show high rates, clearly above the European Union average. In contrast, countries such as the Netherlands and France generally have lower rates.</p>
<p style='text-align: justify; font-size: 20px;'>**Main causes of death.** Ischaemic heart disease is the leading cause among the five conditions in most countries, followed by stroke. However, among people aged 70 and over, stroke has a higher or similar death rate to ischaemic heart disease in countries such as Portugal and Bulgaria.</p>
<p style='text-align: justify; font-size: 20px;'>**Changes with age.** Death rates increase considerably with age. Atrial fibrillation and flutter, as well as hypertensive heart disease, become more important among older people. Hypertensive heart disease is particularly common in Estonia and Bulgaria.</p>
<p style='text-align: justify; font-size: 20px;'>**Differences between countries.** The gap between the countries with the highest and lowest death rates becomes smaller with age. It falls from around twelve times among people aged 15–49 to around four times among those aged 70 and over. This shows that differences between countries are more pronounced for younger people.</p>"""


prevalence_bar_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>**Geographical differences.** Lithuania and Bulgaria have some of the highest rates, especially among people under 70. For those aged 70 and over, Germany and Austria have the highest rates. This suggests that the differences between Eastern and Western Europe are less clear among older people. Slovenia generally has some of the lowest rates.</p>
<p style='text-align: justify; font-size: 20px;'>**Most common conditions.** Ischaemic heart disease is generally the most common condition. Stroke ranks second among people aged 15–49, while peripheral arterial disease becomes more common from age 50 onwards. Among people aged 70 and over, it has higher rates than ischaemic heart disease in countries such as Spain and the Netherlands.</p>
<p style='text-align: justify; font-size: 20px;'>**Changes with age.** Prevalence increases considerably with age. Atrial fibrillation and flutter is much more common among older people, particularly in Austria and Sweden. Hypertensive heart disease has the lowest rates in most countries.</p>
<p style='text-align: justify; font-size: 20px;'>**Differences between countries.** The gap between the highest and lowest national totals becomes smaller with age, falling from around 2.5 times among people aged 15–49 to around 1.7 times among those aged 70 and over. However, these totals should be interpreted with care, as one person may have more than one of these conditions.</p>"""


incidence_bar_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>**Geographical differences.** Bulgaria has the highest rates among people under 70, while Lithuania and Latvia have the highest rates among those aged 70 and over. Germany also shows high rates across all age groups. In contrast, Denmark and France generally have some of the lowest rates.</p>
<p style='text-align: justify; font-size: 20px;'>**Most common conditions.** The most common condition changes depending on age. At the European Union level, ischaemic heart disease has the highest incidence among people aged 15–49 and 70 and over. However, peripheral arterial disease ranks first in the 50–69 age group. Stroke also shows high rates in Bulgaria and, among older people, in Romania and Latvia.</p>
<p style='text-align: justify; font-size: 20px;'>**Changes with age.** Incidence increases considerably with age. Atrial fibrillation and flutter also becomes more common among older people, particularly in Austria and Sweden.</p>
<p style='text-align: justify; font-size: 20px;'>**Differences between countries.** The gap between the highest and lowest national totals remains relatively similar across the three age groups, at around 1.8 times. This is different from mortality, where differences between countries are much larger, especially among younger people.</p>"""

BAR_ANALYSIS = {
    'Deaths': death_bar_analysis,
    'Prevalence': prevalence_bar_analysis,
    'Incidence': incidence_bar_analysis
}


###################### Part 3 ################################

#--------------------- bulbe analysis -------------------- 


EXPENDITURE_BUBBLE_ANALYSIS = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>**Increasing healthcare expenditure.** Overall, healthcare expenditure shows an upward trend over the years across most countries and healthcare functions. This suggests that European countries have generally been spending more on healthcare over time.</p>
<p style='text-align: justify; font-size: 20px;'>**Differences between countries.** The amount spent varies considerably across countries. Some countries consistently report higher healthcare expenditure per inhabitant, while others spend less. These differences can be seen across several healthcare functions.</p>
<p style='text-align: justify; font-size: 20px;'>**Missing data.** Some countries have no reported values for certain healthcare functions. These gaps reflect a lack of available data in Eurostat and do not mean that these countries do not provide or spend money on these healthcare services. Therefore, comparisons should be made with care.</p>
<p style='text-align: justify; font-size: 20px;'>**Main spending categories.** Current healthcare expenditure represents the largest amount of spending, while curative care also accounts for a considerable part of healthcare expenditure. Other functions, such as preventive and rehabilitative care, generally show smaller amounts.</p>"""

# ------------ heatmap analysis ------------------



death_heatmap_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>**Atrial fibrillation and flutter.** All healthcare functions show a positive correlation with deaths from this condition. The strongest relationships are observed for inpatient curative care (0.68) and early disease detection programmes (0.65).</p>
<p style='text-align: justify; font-size: 20px;'>**Other cardiovascular conditions.** Most healthcare functions show negative correlations with deaths from hypertensive heart disease, ischaemic heart disease and stroke. Ischaemic heart disease shows particularly strong negative correlations with curative care (-0.70) and current healthcare expenditure (-0.67). For stroke, prescribed medicines also show a relatively strong negative correlation (-0.61).</p>
<p style='text-align: justify; font-size: 20px;'>**Lower extremity peripheral arterial disease.** Correlations are generally weak and close to zero. This suggests that there is no clear linear relationship between healthcare expenditure and deaths from this condition in the data.</p>"""


prevalence_heatmap_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>**Atrial fibrillation and flutter.** Most healthcare functions show positive correlations with prevalence. Early disease detection programmes have the strongest relationship (0.85), followed by inpatient curative care (0.67).</p>
<p style='text-align: justify; font-size: 20px;'>**Peripheral arterial disease.** Positive correlations are observed across all healthcare functions. Prescribed medicines show the strongest relationship (0.73), followed by current healthcare expenditure (0.62) and preventive care (0.59).</p>
<p style='text-align: justify; font-size: 20px;'>**Other conditions.** Hypertensive heart disease and ischaemic heart disease generally show negative correlations with healthcare expenditure. For stroke, most relationships are weak and close to zero, suggesting no clear linear pattern.</p>"""


incidence_heatmap_analysis = """## Key Findings & Interpretation

<p style='text-align: justify; font-size: 20px;'>**Atrial fibrillation and flutter.** All healthcare functions show positive correlations with incidence. Early disease detection programmes have the strongest relationship (0.82), followed by inpatient curative care (0.75).</p>
<p style='text-align: justify; font-size: 20px;'>**Peripheral arterial disease.** Positive correlations are also observed across all healthcare functions. Prescribed medicines show the strongest relationship (0.71), followed by current healthcare expenditure (0.58).</p>
<p style='text-align: justify; font-size: 20px;'>**Ischaemic heart disease and stroke.** Both conditions show negative correlations with most healthcare functions. The strongest negative relationships are observed between curative care and ischaemic heart disease (-0.59), and between curative care and stroke (-0.59).</p>"""


global_heatmap_analysis = """## Overall Interpretation

<p style='text-align: justify; font-size: 20px;'>The results show that the relationship between healthcare expenditure and cardiovascular diseases varies depending on the condition and the health indicator considered. Atrial fibrillation and flutter generally show positive correlations with healthcare expenditure, particularly for prevalence and incidence. Peripheral arterial disease also shows positive relationships, especially with prescribed medicines. In contrast, ischaemic heart disease and stroke mostly show negative correlations with expenditure.</p>
<p style='text-align: justify; font-size: 20px;'>However, these results should be interpreted with caution. The correlations do not mean that higher healthcare spending causes an increase or decrease in cardiovascular diseases. They only show how these variables are related across countries. In addition, healthcare expenditure covers the entire health system and is not limited to cardiovascular diseases.</p>"""

HEATMAP_ANALYSIS = {
    'Deaths': death_heatmap_analysis,
    'Prevalence': prevalence_heatmap_analysis,
    'Incidence': incidence_heatmap_analysis,
    'Resume': global_heatmap_analysis 
}