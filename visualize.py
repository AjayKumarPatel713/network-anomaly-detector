import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('data/clean_data.csv')

label_count=df['label'].value_counts()
print(label_count)

label_count.plot(kind='bar' , color=['green','red'])

plt.title('Normal vs Attack Traffic')
plt.xlabel('Label')
plt.ylabel('Count')
plt.xticks(rotation=0)
plt.savefig('images/normal_vs_attack_traffic.png')
plt.show()


plt.figure()

protocol_type=df['protocol_type'].value_counts()
print(protocol_type)
protocol_type.plot(kind='pie' , autopct='%1.1f%%')
plt.title('Protocol Type Distribution')
plt.ylabel('')
plt.savefig('images/protocol_type_distribution.png')
plt.show()