# Dynamic Dental Caries Detection System

A rule-based AI web application using Python + Flask that predicts Dental Caries severity based on user-input symptoms, explains the cause-effect relationships, and suggests preventive and curative actions dynamically.

## Features

### 🦷 **Symptoms Input**
- 10 key dental health indicators with 0-5 severity scale
- Real-time severity gauge updates as you input symptoms
- Interactive sliders for each symptom

### 📊 **Analysis Dashboard**
- SHAP-like explanations for symptom contributions
- Causal impact network visualization showing symptom relationships
- Dynamic bar charts and network graphs

### 💡 **Prevention & Cure**
- Personalized treatment recommendations based on severity
- Treatment effectiveness visualization
- Dynamic cure suggestions

### 📱 **Mobile-Friendly Design**
- Fully responsive Bootstrap 5 UI
- Optimized for mobile devices and tablets
- Touch-friendly interface

## Tech Stack

- **Backend**: Python 3.10+, Flask
- **Frontend**: Bootstrap 5, Chart.js, Vis.js
- **Icons**: Bootstrap Icons
- **Styling**: Custom CSS with mobile-first responsive design

## Installation

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**:
   ```bash
   python app.py
   ```

   Or using PowerShell (Windows):
   ```powershell
   .\run.ps1
   ```

3. **Open in Browser**:
   Navigate to `http://localhost:5000`

## Project Structure

```
dental-caries-detection/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── run.ps1               # PowerShell run script
├── run.sh                # Bash run script
└── templates/
    └── index.html        # Main web interface
```

## Symptoms Tracked

1. **Tooth Sensitivity** - Pain response to hot/cold/sweet
2. **Pain While Chewing** - Discomfort during eating
3. **Visible Discoloration** - Staining or color changes
4. **Bad Breath (Halitosis)** - Persistent foul odor
5. **Gum Swelling/Redness** - Inflammation indicators
6. **Food Getting Stuck** - Between teeth issues
7. **Toothache Duration** - How long pain persists
8. **Cavities/Holes Present** - Self-reported cavities
9. **Gum Bleeding** - During brushing/flossing
10. **Jaw/Ear Pain** - Referred pain indicators

## Severity Levels

- **Mild (0-30)**: Early enamel demineralization
- **Moderate (31-70)**: Cavitation started, minor pain
- **Severe (71-100)**: Deep decay, nerve exposure

## Rule-Based AI Logic

The system uses sophisticated rule-based algorithms to:

1. **Calculate Base Severity**: Weighted sum of symptom scores
2. **Apply Causal Inference**: Relationship-based adjustments
3. **Generate Explanations**: SHAP-like contribution analysis
4. **Provide Recommendations**: Context-aware treatment suggestions

## Key Features

### Real-Time Updates
- Severity gauge updates as you move sliders
- All visualizations update dynamically
- No page refreshes required

### Causal Analysis
- Identifies which symptoms most influence outcomes
- Shows "what-if" scenarios for interventions
- Visual network of symptom relationships

### Explainable AI
- Clear explanations for each prediction
- Contribution scores for each symptom
- Treatment effectiveness rankings

### Mobile-First Design
- Responsive layout for all screen sizes
- Touch-optimized controls
- Progressive enhancement

## Usage

1. **Input Symptoms**: Use the sliders to rate each symptom (0-5)
2. **View Real-Time Results**: Watch the severity gauge update
3. **Analyze Results**: Click "Analyze Symptoms" for detailed insights
4. **Explore Tabs**: Switch between Symptoms, Analysis, and Prevention & Cure
5. **Get Recommendations**: View personalized treatment suggestions

## Browser Compatibility

- Chrome/Chromium (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (iOS Safari, Chrome Mobile)

## Development

The application uses:
- **Flask** for the web framework
- **Bootstrap 5** for responsive design
- **Chart.js** for data visualizations
- **Vis.js** for network graphs
- **Custom CSS** for enhanced styling

## License

This project is for educational and demonstration purposes.

---

**Note**: This is a rule-based system for demonstration. For actual medical diagnosis, consult qualified healthcare professionals.
