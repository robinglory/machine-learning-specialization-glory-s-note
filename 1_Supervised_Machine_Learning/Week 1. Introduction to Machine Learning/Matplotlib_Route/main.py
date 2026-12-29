import matplotlib.pyplot as plt
import numpy as np


# # print(plt.matplotlib.__version__)
# # x = np.array([2023, 2024, 2025, 2026, 2027])
# # y = np.array([15, 22, 43, 22, 100])

# လူမျိုုး = np.array(['ကချင်', 'ကယား', 'ကရင်', 'ချင်း', 'ဗမာ', 'မွန်', 'ရခိုင်', 'ရှမ်း'])
# လူဉီးရေ = np.array([15025, 2525151, 1416161, 1661515, 1719127, 1515151, 3625981, 6547892])
# plt.plot(လူမျိုုး, လူဉီးရေ) #This is a line plot
# plt.xlabel('Races')
# plt.ylabel('Population')
# plt.title('Most Populous Ethnic Groups in Myanmar')
# plt.show()

#### Plot Customization
## Labels, Title
x = np.array([2023, 2024, 2025, 2026, 2027])
y = np.array([15, 22, 43, 22, 40])
y2 = np.array([10, 50, 15, 74, 14])
y3 = np.array([5, 40, 65, 20, 85])

plt.xticks(x)

plt.tick_params(axis='both', color = 'blue')

plt.plot(x, y, marker='o', markersize=5, markerfacecolor='yellow',
         markeredgecolor='red', linewidth=2, color='green')

plt.plot(x, y2, marker='o', markersize=5, markerfacecolor='blue',
         markeredgecolor='black', linewidth=2, color='purple')

plt.plot(x, y3, marker='o', markersize=5, markerfacecolor='orange',
         markeredgecolor='brown', linewidth=2, color='pink')


plt.xlabel('Years', fontsize = 15, color = 'black', fontweight = 'bold', fontfamily = 'serif')
plt.ylabel('Values', fontsize = 15, color = 'black', fontweight = 'bold', fontfamily = 'serif')
plt.title('Class Size Plot', fontsize = 25,
               color = 'skyblue', fontweight = 'bold', fontfamily = 'serif')



plt.show()

