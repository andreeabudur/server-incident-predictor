import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

W=30
H=10
N_STEPS=2000

time= np.arange(N_STEPS)
cpu_usage=30+5*np.sin(time/50) + np.random.normal(0,2,N_STEPS)


incident_starts=[400,800,1200,1600]
for starts in incident_starts:
	cpu_usage[starts:starts+20]+=50

labels=np.zeros(N_STEPS)
for start in incident_starts:
	labels[start-H:start]=1

df=pd.DataFrame({'time':time,'cpu_usage':cpu_usage,'label':labels})
df.to_csv('server_metrics.csv',index=False)

plt.plot(df['time'],df['cpu_usage'])
plt.title("CPU Usage with Incidents")
plt.show()