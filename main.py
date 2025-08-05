import wfdb
import numpy as np
import matplotlib.pyplot as plt
import os
import pandas as pd

try:
    folder = r'D:\Education\Python\ECG'
    record_name = 'ECGMRI3T10Ff'
    record_path = os.path.join(folder, record_name)


    if not os.path.exists(folder):
        os.makedirs(folder)  

    record = wfdb.rdrecord(record_path)
    
    if record is None:
        raise ValueError("Failed to read ECG record")
    
    print("Signal Names (Channels):", record.sig_name)
    print("Sampling Frequency:", record.fs)
    print("Shape of Signal Data:", record.p_signal.shape)

    if record.p_signal.shape[1] != 3:
        raise ValueError(f"Expected 3 leads, but found {record.p_signal.shape[1]}")

    lead_I = record.p_signal[:, 0]
    lead_II = record.p_signal[:, 1]
    lead_III = record.p_signal[:, 2]

    if not os.path.exists(folder):
        os.makedirs(folder)

    plt.figure(figsize=(14, 8))
    
    for idx, (lead, title, color) in enumerate(zip(
        [lead_I, lead_II, lead_III],
        ['ECG Lead I', 'ECG Lead II', 'ECG Lead III'],
        ['b', 'g', 'r']
    ), 1):
        plt.subplot(3, 1, idx)
        plt.plot(lead, color=color)
        plt.title(title)
        plt.ylabel('Amplitude (mV)')
        if idx == 3:
            plt.xlabel('Sample')

    plt.tight_layout()
    plt.show()

    for lead, name in zip([lead_I, lead_II, lead_III], ['lead_I', 'lead_II', 'lead_III']):
        np.save(os.path.join(folder, f'{name}.npy'), lead)
        pd.DataFrame(lead).to_csv(os.path.join(folder, f'{name}.csv'), index=False)

    print("Lead extraction and saving complete.")

except FileNotFoundError as e:
    print(f"Error: {e}")
except ValueError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
finally:
    plt.close('all')
