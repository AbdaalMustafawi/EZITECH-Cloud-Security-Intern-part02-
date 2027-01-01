## Set Up Local Storage and Load Sample Delivery Data

### 1. Overview
In this task, I configured local S3 storage using LocalStack and created two S3 buckets to organize delivery records and audit logs. I also generated fictional sample delivery data and uploaded it to the appropriate bucket.

All delivery records generated for this task are fictional and are not associated with any real-world individuals, customers, or deliveries.


### 2. Generate Sample Delivery Data
I created a separate Python script named `delivery_records.py` to generate fictional delivery records.(It must be run before `setup_storage.py`)

The script generates sample delivery information and saves it in a CSV file named:

`delivery_records.csv`

### 3. Created and Started PureDrop Countainer.

``` 
docker compose -f puredrop-storage\dockercompose.yaml config
```
Above command needs to be run before the setup_storage.py ( dockercompose.yml is inside of puredrop-storage folder)

<img width="847" height="323" alt="image" src="https://github.com/user-attachments/assets/f18c8c9b-c2d0-4ebe-a2f6-30dc68d599bd" />

### 3. S3 Bucket Creation

I created two S3 buckets using the Python script `setup_storage.py`.

``` 
python .\setup_storage.py
```

The buckets are:

- **delivery-records:** Used to store sample delivery records in CSV format.
- **audit-logs:** Used to store audit logs documenting the storage setup and related activities.


### 4. Upload Sample Data to S3
After generating the CSV file (manually) and creating bukets, 'delivery_records.csv' was uploaded to the `delivery-records` bucket by the Python script setup_storage.py.

The uploaded file is:

`delivery_records.csv`


### 5. Audit Logging
"setup_storage.py" also configured the `audit-logs` bucket to maintain a record of the activities performed during this task.

The audit log documents:

- Creation of the `delivery-records` bucket.
- Creation of the `audit-logs` bucket.
- Successful upload of the CSV file to the `delivery-records` bucket.
- Successful uploaded activities in the `audit-logs` bucket with the help of setup_storage.py.

### 6. Final Outcome

<img width="845" height="101" alt="image" src="https://github.com/user-attachments/assets/f28e6078-bba6-42c9-a4fa-d7d9e3f8dd6b" />

Successfully completed the local S3 storage setup using LocalStack.

- Generated fictional delivery records using Python.
- Created two S3 buckets.

<img width="839" height="320" alt="image" src="https://github.com/user-attachments/assets/b1f0ab31-d766-4722-b050-a782f924cd39" />

- Uploaded the CSV file to the `delivery-records` bucket with the help of setup_storage.py.

<img width="843" height="273" alt="image" src="https://github.com/user-attachments/assets/c3319c0a-c90a-4a6a-9b30-15cf7bf68807" />

- Maintained an audit log of the setup and upload activities in the `audit-logs` bucket with the help of setup_storage.py.

<img width="839" height="267" alt="image" src="https://github.com/user-attachments/assets/2367cec5-f139-49df-9150-2745e0eff675" />


**Result:** The local S3 storage environment is ready with sample delivery data and a separate bucket for audit logging.

