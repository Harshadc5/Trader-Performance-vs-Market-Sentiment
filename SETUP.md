# Trader Behavior Analysis - Setup and Run Guide

## Quick Setup (5 minutes)

### Step 1: Install Python Dependencies

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy jupyter streamlit plotly
```

### Step 2: Verify Data Files

Ensure these files are in the project directory:
- ✅ fear_greed_index.csv
- ✅ historical_data.csv

### Step 3: Run the Analysis

#### Option A: Run Jupyter Notebook (Recommended)

```bash
jupyter notebook trader_behavior_analysis.ipynb
```

Then: Cell → Run All

**Expected time:** 2-5 minutes

#### Option B: Run Streamlit Dashboard

```bash
streamlit run dashboard.py
```

Dashboard will open at: http://localhost:8501

### Step 4: View Results

After running the notebook, you'll have:
- ✅ Console output with statistics
- ✅ Inline visualizations
- ✅ Generated files:
  - trader_segments.csv
  - trader_archetypes.csv
  - insight_1_performance_by_sentiment.png
  - insight_2_segment_performance.png
  - insight_3_time_series_trends.png
  - predictive_model_feature_importance.png
  - trader_clustering_archetypes.png

---

## Troubleshooting

### Issue: Module not found
**Solution:** Install missing package
```bash
pip install <package_name>
```

### Issue: Data file not found
**Solution:** Ensure CSV files are in the same directory as the notebook

### Issue: Streamlit won't start
**Solution:** 
```bash
pip install --upgrade streamlit
streamlit run dashboard.py
```

### Issue: Notebook kernel crashes
**Solution:** Reduce data size or increase RAM allocation

---

## File Descriptions

| File | Purpose |
|------|---------|
| trader_behavior_analysis.ipynb | Main analysis notebook |
| dashboard.py | Interactive Streamlit dashboard |
| README.md | Comprehensive project documentation |
| SUMMARY.md | 1-page executive summary |
| requirements.txt | Python dependencies |
| SETUP.md | This file |

---

## Expected Outputs

### Console Output
- Data quality assessment (rows, columns, missing values)
- Statistical test results (t-tests, p-values)
- Segment summaries
- Strategy recommendations
- Model performance metrics

### Visualizations (PNG files)
1. Performance by sentiment (4 subplots)
2. Segment performance analysis (4 subplots)
3. Time series trends (3 subplots)
4. Feature importance chart
5. Clustering visualization (2 subplots)

### Data Files (CSV)
- trader_segments.csv: Trader profiles with segments
- trader_archetypes.csv: Clustered trader types

---

## Running on Different Systems

### Windows
```powershell
# Install packages
pip install -r requirements.txt

# Run notebook
jupyter notebook trader_behavior_analysis.ipynb

# Run dashboard
streamlit run dashboard.py
```

### macOS / Linux
```bash
# Install packages
pip3 install -r requirements.txt

# Run notebook
jupyter notebook trader_behavior_analysis.ipynb

# Run dashboard
streamlit run dashboard.py
```

### Google Colab (Alternative)
1. Upload notebook to Google Drive
2. Open with Google Colab
3. Upload CSV files to Colab session
4. Run all cells

---

## Performance Notes

- **Dataset size:** 211K+ trades, 2.6K sentiment readings
- **Memory usage:** ~500MB RAM recommended
- **Processing time:** 2-5 minutes on modern hardware
- **Output size:** ~20MB (notebook + images + CSVs)

---

## Next Steps After Running

1. Review README.md for methodology details
2. Read SUMMARY.md for key insights
3. Explore dashboard.py for interactive analysis
4. Examine generated PNG files for publication-quality charts
5. Review trader_segments.csv for segment assignments

---

## Contact

For issues or questions about running this analysis:
- Check README.md for detailed documentation
- Review code comments in the notebook
- Verify all dependencies are installed

**Submission for:** Junior Data Scientist - Trader Behavior Insights  
**Company:** Primetrade.ai
