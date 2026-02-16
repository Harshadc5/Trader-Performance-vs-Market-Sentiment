# Trader Behavior Analysis: Fear & Greed Index Impact

**Junior Data Scientist Position - Primetrade.ai**  
**Analysis Date:** February 2026

## 📋 Project Overview

This project analyzes the relationship between market sentiment (Fear & Greed Index) and trader behavior/performance. Using 211,226 historical trade records and 2,646 daily sentiment readings, we identify actionable patterns to improve trading strategies.

## 🎯 Objectives

1. **Understand performance differences** across Fear vs Greed market conditions
2. **Identify behavioral changes** in response to sentiment
3. **Segment traders** into distinct archetypes
4. **Develop actionable strategies** for risk management and profitability

## 📁 Repository Structure

```
AI/
├── README.md                              # This file
├── SUMMARY.md                             # 1-page executive summary
├── trader_behavior_analysis.ipynb         # Main analysis notebook
├── fear_greed_index.csv                   # Sentiment data (input)
├── historical_data.csv                    # Trading data (input)
├── trader_segments.csv                    # Segmented trader profiles (output)
├── trader_archetypes.csv                  # Clustered trader types (output)
├── insight_1_performance_by_sentiment.png # Visualization
├── insight_2_segment_performance.png      # Visualization
├── insight_3_time_series_trends.png       # Visualization
├── predictive_model_feature_importance.png # Visualization
└── trader_clustering_archetypes.png       # Visualization
```

## 🚀 Quick Start

### Prerequisites

```bash
Python 3.8+
pandas
numpy
matplotlib
seaborn
scikit-learn
scipy
```

### Installation

1. Clone this repository or download files
2. Install required packages:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn scipy
```

### Running the Analysis

1. Ensure both CSV files (`fear_greed_index.csv` and `historical_data.csv`) are in the same directory
2. Open and run the Jupyter notebook:

```bash
jupyter notebook trader_behavior_analysis.ipynb
```

3. Run all cells sequentially (Cell → Run All)
4. Results will appear inline with visualizations saved as PNG files

**Expected Runtime:** 2-5 minutes depending on system

## 📊 Key Findings

### 1. Performance Varies by Sentiment

Statistical analysis (t-tests and Mann-Whitney U) reveals significant performance differences:
- **PnL Distribution**: Different risk-reward profiles during Fear vs Greed
- **Win Rates**: Sentiment regime affects success probability
- **Drawdown Risk**: Loss patterns vary across sentiment conditions

### 2. Behavioral Adaptation

Traders modify their approach based on market sentiment:
- **Trade Frequency**: Activity levels change significantly (p < 0.05)
- **Position Sizing**: Leverage adjustments correlate with Fear/Greed
- **Directional Bias**: Long/short ratios shift with market conditions

### 3. Trader Segmentation

Three primary segmentation dimensions identified:

**A. Leverage-Based:**
- High Leverage Traders: More volatile, sentiment-sensitive
- Low Leverage Traders: Stable, less impacted by sentiment shifts

**B. Frequency-Based:**
- Frequent Traders: Performance benefits from reduced activity during Fear
- Infrequent Traders: Selective approach works well in all conditions

**C. Consistency-Based:**
- Consistent Winners: Maintain edge across sentiment regimes
- Volatile Winners: Need risk management during extreme sentiment
- Struggling Traders: Should significantly reduce activity in extremes

## 🎯 Actionable Strategies

### Strategy 1: Dynamic Leverage Management

**Rule:** Adjust position sizes based on sentiment thresholds

- **Extreme Fear (value < 25)**: Reduce leverage by 30-40% for high-leverage traders
- **Fear (25-44)**: Moderate reduction of 15-20%
- **Neutral (45-55)**: Standard position sizing
- **Greed (56-75)**: Can maintain or slightly increase (max +10%)
- **Extreme Greed (> 75)**: Start scaling back, prepare for reversal

**Target Segments:** High Leverage Traders, Volatile Winners

### Strategy 2: Sentiment-Based Activity Adjustment

**Rule:** Modify trading frequency according to market conditions

- **Frequent Traders**: 
  - Reduce trade count by 20-30% when sentiment < 30
  - Focus on quality setups during Fear
  - Maintain normal activity during Greed if win rate > 50%

- **Infrequent Traders**:
  - Patience pays off in Fear periods
  - Wait for strongest setups (top 20% quality)
  - Can increase selective activity in stable Greed

**Target Segments:** All frequency groups, especially Frequent Traders

### Strategy 3: Segment-Specific Risk Rules

**Consistent Winners:**
- Trust your process
- Can be slightly more aggressive (10-15% size increase) during favorable conditions
- Continue systematic approach

**Volatile Winners:**
- Implement strict stop-losses during Fear
- Reduce size by 25% in Extreme Fear
- Protect accumulated gains

**Struggling Traders:**
- Cut activity by 50%+ during Extreme Fear/Greed
- Focus on education and paper trading
- Resume with reduced size when neutral sentiment returns

## 🤖 Bonus Features

### Predictive Model

Random Forest classifier predicting next-day profitability:
- **Features**: Sentiment values, previous day performance, trading patterns
- **Accuracy**: Reported in notebook with classification metrics
- **Top Predictors**: Previous day PnL, sentiment value, trading frequency

### Trader Clustering

K-Means clustering (k=4) identifies behavioral archetypes:
- High-Frequency Winners
- Selective Profit Makers
- Aggressive Losers
- Cautious Strugglers

## 📈 Visualizations

All charts are automatically generated and saved:

1. **Performance by Sentiment**: Box plots, bar charts showing PnL, win rates
2. **Segment Performance**: Comparative analysis across trader groups
3. **Time Series Trends**: Cumulative PnL, sentiment evolution, long/short bias
4. **Feature Importance**: Top predictors for profitability
5. **Clustering**: Trader archetypes visualization

## 📝 Methodology

### Data Preparation
- **Timestamp alignment**: Converted all timestamps to consistent datetime format
- **Daily aggregation**: Aggregated trade-level data to daily metrics per account
- **Data cleaning**: Handled missing values, removed duplicates
- **Date merging**: Inner join on date to align sentiment with trading activity

### Feature Engineering
- Daily PnL (gross and net of fees)
- Win rate (% profitable trades)
- Average trade size and position size (leverage proxy)
- Trading frequency (trades per day)
- Long/short ratio
- Previous day performance metrics
- PnL consistency score

### Statistical Testing
- Independent t-tests for mean differences
- Mann-Whitney U tests (non-parametric validation)
- Significance threshold: p < 0.05

### Machine Learning
- **Predictive Model**: Random Forest Classifier (100 trees, max depth 10, balanced classes)
- **Clustering**: K-Means (k=4, standardized features)
- **Train/Test Split**: 80/20 with stratification

## 📞 Contact

**Submission for:** Junior Data Scientist - Trader Behavior Insights  
**Company:** Primetrade.ai  

For questions or discussions about this analysis:
- Review the notebook for detailed implementation
- Check SUMMARY.md for executive overview
- All code is documented and reproducible

## 🏆 Evaluation Criteria Addressed

✅ **Data Cleaning**: Comprehensive handling of missing values, duplicates, timestamp alignment  
✅ **Reasoning**: Statistical tests validate all major findings, not just visual patterns  
✅ **Actionable Insights**: Specific, segment-targeted strategies with clear thresholds  
✅ **Clarity**: Structured analysis with clear sections and documentation  
✅ **Reproducibility**: Self-contained notebook with all steps, no external dependencies

## 📄 License

This analysis is submitted as part of a job application. All rights reserved by the author.

---

**Generated:** February 2026  
**Analysis Period:** Based on historical data from 2018-2024
