**# Deployment Runbook**

**## Predictive Maintenance Dashboard with Real-Time Alerts**



**### 1. Prerequisites**



**Required software:**

**- Windows 10/11**

**- Python 3.11+**

**- Docker Desktop**

**- WSL 2**

**- Power BI Desktop (for dashboard visualization)**



**### 2. Project Setup**



**Open CMD and navigate to the project directory:**



**```cmd**

**cd /d "C:\\Users\\HP\\OneDrive\\Desktop\\Predictive-Maintenance"**

**```**



**### 3. Build Docker Image**



**```cmd**

**docker build -t predictive-maintenance .**

**```**



**Verify the image:**



**```cmd**

**docker images**

**```**



**### 4. Start Predictive Maintenance Monitoring**



**```cmd**

**docker run --name predictive-monitor -v "%cd%\\logs:/app/logs" predictive-maintenance**

**```**



**The application will:**

**- Generate simulated sensor readings every 2 seconds.**

**- Validate incoming sensor data.**

**- Predict machine failure probability.**

**- Classify machine status.**

**- Trigger webhook alerts at probability >= 70%.**

**- Save readings to CSV logs.**



**### 5. Stop Monitoring**



**Press:**



**`Ctrl + C`**



**### 6. View Monitoring Logs**



**```cmd**

**type logs\\sensor\_logs.csv**

**```**



**View data quality errors:**



**```cmd**

**type logs\\data\_quality\_errors.csv**

**```**



**### 7. Restart Deployment**



**Remove the stopped container:**



**```cmd**

**docker rm predictive-monitor**

**```**



**Start a new container:**



**```cmd**

**docker run --name predictive-monitor -v "%cd%\\logs:/app/logs" predictive-maintenance**

**```**



**### 8. Rebuild After Code Changes**



**```cmd**

**docker build -t predictive-maintenance .**

**```**



**Remove the old container and run the updated image again.**



**### 9. Troubleshooting**



**| Problem | Resolution |**

**|---|---|**

**| Docker engine unavailable | Start Docker Desktop |**

**| Dockerfile not found | Verify project directory and filename |**

**| Model loading error | Verify models/random\_forest.pkl exists |**

**| Missing Python dependency | Update requirements.txt and rebuild |**

**| Container name already exists | Run docker rm predictive-monitor |**

**| No logs generated | Check logs folder and volume mapping |**

**| Webhook not received | Verify webhook configuration and connectivity |**



**### 10. Important Limitations**



**- Sensor data is simulated, not collected from physical machines.**

**- The simulator produces approximately 0.5 readings per second.**

**- The model predicts the dataset's machine failure label; validated 24-hour-ahead forecasting is not established.**

**- Power BI CSV refresh is manual.**

**- Drift detection is a demonstration-level statistical check.**



**### 11. Deployment Verification**



**Deployment is considered successful when:**

**- Docker image builds successfully.**

**- Container starts without errors.**

**- Model loads successfully.**

**- Sensor readings and predictions are generated.**

**- CSV logs are saved in the project directory.**

**- Container stops cleanly.**

