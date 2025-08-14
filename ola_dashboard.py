# Ola Data Analysis Dashboard
# Comprehensive analysis and visualization of Ola booking data

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Set style for visualizations
plt.style.use('default')
sns.set_palette("husl")

print("🚗 OLA DATA ANALYSIS DASHBOARD")
print("="*50)

# =============================================================================
# 1. DATA LOADING AND PREPROCESSING
# =============================================================================

def load_and_clean_data(file_path):
    """
    Load and clean the Ola booking data
    """
    try:
        # Load data
        df = pd.read_csv(file_path)
        print(f"✅ Data loaded successfully: {df.shape[0]} rows, {df.shape[1]} columns")
        
        # Display basic info
        print("\n📊 Dataset Overview:")
        print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
        print(f"Total bookings: {len(df):,}")
        
        # Convert date and time columns
        df['Date'] = pd.to_datetime(df['Date'])
        df['Time'] = pd.to_datetime(df['Time'], format='%H:%M:%S').dt.time
        
        # Create additional time-based features
        df['Day_of_Week'] = df['Date'].dt.day_name()
        df['Month'] = df['Date'].dt.month_name()
        df['Hour'] = pd.to_datetime(df['Time'], format='%H:%M:%S').dt.hour
        df['Date_Only'] = df['Date'].dt.date
        
        # Clean column names for easier access
        df.columns = df.columns.str.replace(' ', '_').str.replace('(', '').str.replace(')', '')
        
        return df
    
    except FileNotFoundError:
        print("❌ Error: Dataset file not found. Please ensure 'Bengaluru_Ola_Booking_Data.csv' is in the current directory")
        return None
    except Exception as e:
        print(f"❌ Error loading data: {str(e)}")
        return None

# Load the data (uncomment and modify path as needed)
# df = load_and_clean_data('Bengaluru_Ola_Booking_Data.csv')

# For demonstration, create sample data structure
print("📝 Creating sample data for demonstration...")

# Sample data creation (replace with actual data loading)
np.random.seed(42)
n_samples = 1000

sample_data = {
    'Date': pd.date_range('2024-01-01', periods=n_samples, freq='H')[:n_samples],
    'Time': [f"{np.random.randint(0,24):02d}:{np.random.randint(0,60):02d}:00" for _ in range(n_samples)],
    'Booking_ID': [f"CNR{1000000000 + i}" for i in range(n_samples)],
    'Booking_Status': np.random.choice(['Success', 'Cancelled by Customer', 'Cancelled by Driver'], 
                                     n_samples, p=[0.62, 0.20, 0.18]),
    'Customer_ID': [f"CUST_{i%200 + 1000}" for i in range(n_samples)],
    'Vehicle_Type': np.random.choice(['Auto', 'Prime Sedan', 'Prime SUV', 'Bike', 'Prime Plus'], 
                                   n_samples, p=[0.35, 0.25, 0.15, 0.15, 0.10]),
    'Pickup_Location': np.random.choice([f'Location_{i}' for i in range(1, 51)], n_samples),
    'Drop_Location': np.random.choice([f'Location_{i}' for i in range(1, 51)], n_samples),
    'Booking_Value': np.random.lognormal(5.5, 0.8, n_samples),
    'Payment_Method': np.random.choice(['UPI', 'Cash', 'Card', 'Wallet'], n_samples, p=[0.4, 0.3, 0.2, 0.1]),
    'Ride_Distance': np.random.exponential(8, n_samples),
    'Driver_Ratings': np.random.beta(8, 1.5, n_samples) * 4 + 1,  # Skewed towards higher ratings
    'Customer_Rating': np.random.beta(7, 1.8, n_samples) * 4 + 1,
    'Cancelled_Rides_by_Customer': np.random.choice(['Yes', 'No'], n_samples, p=[0.07, 0.93]),
    'Cancelled_Rides_by_Driver': np.random.choice(['Personal & Car related issue', 'Traffic', '', ''], 
                                                n_samples, p=[0.12, 0.06, 0.4, 0.42]),
    'Incomplete_Rides': np.random.choice(['Yes', 'No'], n_samples, p=[0.05, 0.95])
}

df = pd.DataFrame(sample_data)
df['Date'] = pd.to_datetime(df['Date'])
df['Day_of_Week'] = df['Date'].dt.day_name()
df['Month'] = df['Date'].dt.month_name()
df['Hour'] = pd.to_datetime(df['Time'], format='%H:%M:%S').dt.hour

print(f"✅ Sample data created: {df.shape[0]} rows, {df.shape[1]} columns")

# =============================================================================
# 2. DATA EXPLORATION AND SUMMARY STATISTICS
# =============================================================================

def generate_summary_stats(df):
    """Generate comprehensive summary statistics"""
    
    print("\n📈 BUSINESS METRICS SUMMARY")
    print("="*50)
    
    # Key metrics
    total_bookings = len(df)
    successful_bookings = len(df[df['Booking_Status'] == 'Success'])
    total_revenue = df[df['Booking_Status'] == 'Success']['Booking_Value'].sum()
    avg_booking_value = df[df['Booking_Status'] == 'Success']['Booking_Value'].mean()
    
    print(f"📊 Total Bookings: {total_bookings:,}")
    print(f"✅ Successful Bookings: {successful_bookings:,} ({successful_bookings/total_bookings*100:.1f}%)")
    print(f"💰 Total Revenue: ₹{total_revenue:,.2f}")
    print(f"💵 Average Booking Value: ₹{avg_booking_value:.2f}")
    
    # Booking status breakdown
    print(f"\n🔍 Booking Status Breakdown:")
    status_counts = df['Booking_Status'].value_counts()
    for status, count in status_counts.items():
        percentage = (count / total_bookings) * 100
        print(f"   {status}: {count:,} ({percentage:.1f}%)")
    
    # Vehicle type popularity
    print(f"\n🚗 Vehicle Type Distribution:")
    vehicle_counts = df['Vehicle_Type'].value_counts()
    for vehicle, count in vehicle_counts.items():
        percentage = (count / total_bookings) * 100
        print(f"   {vehicle}: {count:,} ({percentage:.1f}%)")
    
    # Payment method analysis
    print(f"\n💳 Payment Method Usage:")
    payment_counts = df['Payment_Method'].value_counts()
    for method, count in payment_counts.items():
        percentage = (count / total_bookings) * 100
        print(f"   {method}: {count:,} ({percentage:.1f}%)")
    
    return {
        'total_bookings': total_bookings,
        'successful_bookings': successful_bookings,
        'total_revenue': total_revenue,
        'avg_booking_value': avg_booking_value,
        'success_rate': successful_bookings/total_bookings*100
    }

summary_stats = generate_summary_stats(df)

# =============================================================================
# 3. VISUALIZATION FUNCTIONS
# =============================================================================

def create_booking_status_chart(df):
    """Create booking status visualization"""
    
    fig = make_subplots(
        rows=1, cols=2,
        specs=[[{"type": "pie"}, {"type": "bar"}]],
        subplot_titles=("Booking Status Distribution", "Success Rate by Vehicle Type"),
        horizontal_spacing=0.1
    )
    
    # Pie chart for booking status
    status_counts = df['Booking_Status'].value_counts()
    colors = ['#2E8B57', '#FF6B6B', '#FFA500']
    
    fig.add_trace(
        go.Pie(
            labels=status_counts.index,
            values=status_counts.values,
            hole=0.4,
            marker=dict(colors=colors),
            textinfo='label+percent',
            textposition='outside'
        ),
        row=1, col=1
    )
    
    # Bar chart for success rate by vehicle type
    vehicle_success = df.groupby('Vehicle_Type').agg({
        'Booking_Status': lambda x: (x == 'Success').mean() * 100
    }).round(1)
    vehicle_success = vehicle_success.sort_values('Booking_Status', ascending=True)
    
    fig.add_trace(
        go.Bar(
            y=vehicle_success.index,
            x=vehicle_success['Booking_Status'],
            orientation='h',
            marker=dict(color='#4CAF50'),
            text=vehicle_success['Booking_Status'].astype(str) + '%',
            textposition='outside'
        ),
        row=1, col=2
    )
    
    fig.update_layout(
        title="📊 Booking Performance Overview",
        height=500,
        showlegend=False
    )
    
    fig.update_xaxes(title_text="Success Rate (%)", row=1, col=2)
    fig.update_yaxes(title_text="Vehicle Type", row=1, col=2)
    
    return fig

def create_revenue_analysis_chart(df):
    """Create revenue analysis visualization"""
    
    # Filter successful bookings only
    success_df = df[df['Booking_Status'] == 'Success'].copy()
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Revenue by Payment Method", "Revenue by Vehicle Type", 
                       "Daily Revenue Trend", "Booking Value Distribution"),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "scatter"}, {"type": "histogram"}]]
    )
    
    # Revenue by payment method
    payment_revenue = success_df.groupby('Payment_Method')['Booking_Value'].sum().sort_values(ascending=False)
    fig.add_trace(
        go.Bar(x=payment_revenue.index, y=payment_revenue.values, 
               marker=dict(color='#FF9800'), name="Payment Method"),
        row=1, col=1
    )
    
    # Revenue by vehicle type
    vehicle_revenue = success_df.groupby('Vehicle_Type')['Booking_Value'].sum().sort_values(ascending=False)
    fig.add_trace(
        go.Bar(x=vehicle_revenue.index, y=vehicle_revenue.values,
               marker=dict(color='#2196F3'), name="Vehicle Type"),
        row=1, col=2
    )
    
    # Daily revenue trend
    daily_revenue = success_df.groupby('Date')['Booking_Value'].sum().reset_index()
    fig.add_trace(
        go.Scatter(x=daily_revenue['Date'], y=daily_revenue['Booking_Value'],
                  mode='lines+markers', marker=dict(color='#4CAF50'), name="Daily Revenue"),
        row=2, col=1
    )
    
    # Booking value distribution
    fig.add_trace(
        go.Histogram(x=success_df['Booking_Value'], nbinsx=30, 
                    marker=dict(color='#9C27B0'), name="Value Distribution"),
        row=2, col=2
    )
    
    fig.update_layout(
        title="💰 Revenue Analysis Dashboard",
        height=700,
        showlegend=False
    )
    
    # Update axis labels
    fig.update_xaxes(title_text="Payment Method", row=1, col=1)
    fig.update_yaxes(title_text="Revenue (₹)", row=1, col=1)
    fig.update_xaxes(title_text="Vehicle Type", row=1, col=2)
    fig.update_yaxes(title_text="Revenue (₹)", row=1, col=2)
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Revenue (₹)", row=2, col=1)
    fig.update_xaxes(title_text="Booking Value (₹)", row=2, col=2)
    fig.update_yaxes(title_text="Frequency", row=2, col=2)
    
    return fig

def create_operational_metrics_chart(df):
    """Create operational metrics visualization"""
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Bookings by Hour", "Bookings by Day of Week", 
                       "Top Pickup Locations", "Ratings Distribution"),
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "box"}]]
    )
    
    # Hourly booking pattern
    hourly_bookings = df.groupby('Hour').size()
    fig.add_trace(
        go.Bar(x=hourly_bookings.index, y=hourly_bookings.values,
               marker=dict(color='#FF5722'), name="Hourly"),
        row=1, col=1
    )
    
    # Day of week pattern
    day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    daily_bookings = df.groupby('Day_of_Week').size().reindex(day_order)
    fig.add_trace(
        go.Bar(x=daily_bookings.index, y=daily_bookings.values,
               marker=dict(color='#607D8B'), name="Daily"),
        row=1, col=2
    )
    
    # Top pickup locations
    top_locations = df['Pickup_Location'].value_counts().head(10)
    fig.add_trace(
        go.Bar(y=top_locations.index, x=top_locations.values, orientation='h',
               marker=dict(color='#795548'), name="Locations"),
        row=2, col=1
    )
    
    # Ratings distribution
    ratings_data = [df['Driver_Ratings'].dropna(), df['Customer_Rating'].dropna()]
    for i, (data, name) in enumerate(zip(ratings_data, ['Driver Ratings', 'Customer Ratings'])):
        fig.add_trace(
            go.Box(y=data, name=name, boxpoints='outliers'),
            row=2, col=2
        )
    
    fig.update_layout(
        title="⚙️ Operational Metrics Dashboard",
        height=700,
        showlegend=False
    )
    
    # Update axis labels
    fig.update_xaxes(title_text="Hour of Day", row=1, col=1)
    fig.update_yaxes(title_text="Number of Bookings", row=1, col=1)
    fig.update_xaxes(title_text="Day of Week", row=1, col=2)
    fig.update_yaxes(title_text="Number of Bookings", row=1, col=2)
    fig.update_xaxes(title_text="Number of Bookings", row=2, col=1)
    fig.update_yaxes(title_text="Pickup Location", row=2, col=1)
    fig.update_yaxes(title_text="Rating", row=2, col=2)
    
    return fig

def create_cancellation_analysis_chart(df):
    """Create cancellation analysis visualization"""
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Customer Cancellation Reasons", "Driver Cancellation Analysis", 
                       "Cancellation Rate by Vehicle Type", "Cancellation Trends by Hour"),
        specs=[[{"type": "pie"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "line"}]]
    )
    
    # Customer cancellation reasons (simulated data)
    customer_reasons = {
        'Driver not moving to pickup': 35,
        'Change of plans': 25,
        'Long wait time': 20,
        'Found alternative': 15,
        'Other': 5
    }
    
    fig.add_trace(
        go.Pie(
            labels=list(customer_reasons.keys()),
            values=list(customer_reasons.values()),
            hole=0.3,
            marker=dict(colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
        ),
        row=1, col=1
    )
    
    # Driver cancellation analysis
    driver_cancel = df[df['Cancelled_Rides_by_Driver'] != '']['Cancelled_Rides_by_Driver'].value_counts()
    fig.add_trace(
        go.Bar(
            x=driver_cancel.values,
            y=driver_cancel.index,
            orientation='h',
            marker=dict(color='#E17055')
        ),
        row=1, col=2
    )
    
    # Cancellation rate by vehicle type
    vehicle_cancel = df.groupby('Vehicle_Type').agg({
        'Booking_Status': lambda x: ((x == 'Cancelled by Customer') | (x == 'Cancelled by Driver')).mean() * 100
    }).round(1)
    
    fig.add_trace(
        go.Bar(
            x=vehicle_cancel.index,
            y=vehicle_cancel['Booking_Status'],
            marker=dict(color='#6C5CE7'),
            text=vehicle_cancel['Booking_Status'].astype(str) + '%',
            textposition='outside'
        ),
        row=2, col=1
    )
    
    # Cancellation trends by hour
    hourly_cancel = df.groupby('Hour').agg({
        'Booking_Status': lambda x: ((x == 'Cancelled by Customer') | (x == 'Cancelled by Driver')).mean() * 100
    })
    
    fig.add_trace(
        go.Scatter(
            x=hourly_cancel.index,
            y=hourly_cancel['Booking_Status'],
            mode='lines+markers',
            marker=dict(color='#FD79A8'),
            line=dict(width=3)
        ),
        row=2, col=2
    )
    
    fig.update_layout(
        title="❌ Cancellation Analysis Dashboard",
        height=700,
        showlegend=False
    )
    
    fig.update_xaxes(title_text="Frequency", row=1, col=2)
    fig.update_yaxes(title_text="Cancellation Reason", row=1, col=2)
    fig.update_xaxes(title_text="Vehicle Type", row=2, col=1)
    fig.update_yaxes(title_text="Cancellation Rate (%)", row=2, col=1)
    fig.update_xaxes(title_text="Hour of Day", row=2, col=2)
    fig.update_yaxes(title_text="Cancellation Rate (%)", row=2, col=2)
    
    return fig

def create_customer_insights_chart(df):
    """Create customer insights visualization"""
    
    # Customer analysis
    customer_stats = df.groupby('Customer_ID').agg({
        'Booking_ID': 'count',
        'Booking_Value': ['sum', 'mean'],
        'Driver_Ratings': 'mean',
        'Booking_Status': lambda x: (x == 'Success').sum()
    }).round(2)
    
    customer_stats.columns = ['Total_Rides', 'Total_Spent', 'Avg_Booking_Value', 'Avg_Driver_Rating', 'Successful_Rides']
    customer_stats['Success_Rate'] = (customer_stats['Successful_Rides'] / customer_stats['Total_Rides'] * 100).round(1)
    
    # Get top customers
    top_customers = customer_stats.nlargest(20, 'Total_Spent')
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=("Top Customers by Spending", "Customer Ride Frequency Distribution", 
                       "Customer Success Rate vs Spending", "Rating Distribution by Customer Segment"),
        specs=[[{"type": "bar"}, {"type": "histogram"}],
               [{"type": "scatter"}, {"type": "box"}]]
    )
    
    # Top customers by spending
    fig.add_trace(
        go.Bar(
            x=top_customers.index[:10],
            y=top_customers['Total_Spent'][:10],
            marker=dict(color='#00BCD4'),
            text=top_customers['Total_Spent'][:10].round(0).astype(int),
            textposition='outside'
        ),
        row=1, col=1
    )
    
    # Customer ride frequency distribution
    fig.add_trace(
        go.Histogram(
            x=customer_stats['Total_Rides'],
            nbinsx=20,
            marker=dict(color='#FF9800')
        ),
        row=1, col=2
    )
    
    # Success rate vs spending scatter
    fig.add_trace(
        go.Scatter(
            x=customer_stats['Total_Spent'],
            y=customer_stats['Success_Rate'],
            mode='markers',
            marker=dict(
                size=customer_stats['Total_Rides'],
                color=customer_stats['Avg_Driver_Rating'],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title="Avg Rating")
            ),
            text=customer_stats.index,
            hovertemplate="Customer: %{text}<br>Spent: ₹%{x:.0f}<br>Success Rate: %{y}%<br>Total Rides: %{marker.size}"
        ),
        row=2, col=1
    )
    
    # Rating distribution by customer segments
    # Segment customers by spending
    customer_stats['Segment'] = pd.cut(customer_stats['Total_Spent'], 
                                     bins=3, labels=['Low Spender', 'Medium Spender', 'High Spender'])
    
    for segment in customer_stats['Segment'].unique():
        if pd.notna(segment):
            segment_data = customer_stats[customer_stats['Segment'] == segment]['Avg_Driver_Rating'].dropna()
            fig.add_trace(
                go.Box(y=segment_data, name=str(segment)),
                row=2, col=2
            )
    
    fig.update_layout(
        title="👥 Customer Insights Dashboard",
        height=700
    )
    
    fig.update_xaxes(title_text="Customer ID", row=1, col=1)
    fig.update_yaxes(title_text="Total Spending (₹)", row=1, col=1)
    fig.update_xaxes(title_text="Number of Rides", row=1, col=2)
    fig.update_yaxes(title_text="Number of Customers", row=1, col=2)
    fig.update_xaxes(title_text="Total Spending (₹)", row=2, col=1)
    fig.update_yaxes(title_text="Success Rate (%)", row=2, col=1)
    fig.update_yaxes(title_text="Average Driver Rating", row=2, col=2)
    
    return fig, customer_stats

# =============================================================================
# 4. ADVANCED ANALYTICS
# =============================================================================

def perform_advanced_analytics(df):
    """Perform advanced analytics on the dataset"""
    
    print("\n🔬 ADVANCED ANALYTICS")
    print("="*50)
    
    # 1. Peak hours analysis
    hourly_stats = df.groupby('Hour').agg({
        'Booking_ID': 'count',
        'Booking_Value': 'mean',
        'Booking_Status': lambda x: (x == 'Success').mean()
    }).round(2)
    
    hourly_stats.columns = ['Total_Bookings', 'Avg_Booking_Value', 'Success_Rate']
    peak_hours = hourly_stats.nlargest(3, 'Total_Bookings')
    
    print("⏰ Peak Booking Hours:")
    for hour, stats in peak_hours.iterrows():
        print(f"   {hour:02d}:00 - {stats['Total_Bookings']} bookings (Success: {stats['Success_Rate']*100:.1f}%)")
    
    # 2. Vehicle performance analysis
    vehicle_performance = df.groupby('Vehicle_Type').agg({
        'Booking_ID': 'count',
        'Booking_Value': ['mean', 'sum'],
        'Ride_Distance': 'mean',
        'Driver_Ratings': 'mean',
        'Booking_Status': lambda x: (x == 'Success').mean()
    }).round(2)
    
    vehicle_performance.columns = ['Total_Bookings', 'Avg_Booking_Value', 'Total_Revenue', 
                                 'Avg_Distance', 'Avg_Rating', 'Success_Rate']
    
    print(f"\n🚗 Best Performing Vehicle Type:")
    best_vehicle = vehicle_performance.loc[vehicle_performance['Total_Revenue'].idxmax()]
    print(f"   {vehicle_performance['Total_Revenue'].idxmax()}")
    print(f"   Revenue: ₹{best_vehicle['Total_Revenue']:,.2f}")
    print(f"   Success Rate: {best_vehicle['Success_Rate']*100:.1f}%")
    print(f"   Average Rating: {best_vehicle['Avg_Rating']:.2f}")
    
    # 3. Weekend vs Weekday analysis
    df['Is_Weekend'] = df['Day_of_Week'].isin(['Saturday', 'Sunday'])
    weekend_comparison = df.groupby('Is_Weekend').agg({
        'Booking_ID': 'count',
        'Booking_Value': 'mean',
        'Booking_Status': lambda x: (x == 'Success').mean()
    }).round(2)
    
    print(f"\n📅 Weekend vs Weekday Comparison:")
    print(f"   Weekday Bookings: {weekend_comparison.loc[False, 'Booking_ID']}")
    print(f"   Weekend Bookings: {weekend_comparison.loc[True, 'Booking_ID']}")
    print(f"   Weekend Premium: {((weekend_comparison.loc[True, 'Booking_Value'] / weekend_comparison.loc[False, 'Booking_Value']) - 1) * 100:.1f}%")
    
    # 4. Payment method insights
    payment_analysis = df[df['Booking_Status'] == 'Success'].groupby('Payment_Method').agg({
        'Booking_Value': ['count', 'sum', 'mean'],
        'Driver_Ratings': 'mean'
    }).round(2)
    
    payment_analysis.columns = ['Transaction_Count', 'Total_Revenue', 'Avg_Transaction', 'Avg_Rating']
    
    print(f"\n💳 Payment Method Insights:")
    for method, stats in payment_analysis.iterrows():
        market_share = (stats['Transaction_Count'] / payment_analysis['Transaction_Count'].sum()) * 100
        print(f"   {method}: {market_share:.1f}% market share, ₹{stats['Avg_Transaction']:.2f} avg transaction")
    
    return {
        'hourly_stats': hourly_stats,
        'vehicle_performance': vehicle_performance,
        'weekend_comparison': weekend_comparison,
        'payment_analysis': payment_analysis
    }

analytics_results = perform_advanced_analytics(df)

# =============================================================================
# 5. BUSINESS RECOMMENDATIONS
# =============================================================================

def generate_business_recommendations(df, analytics_results):
    """Generate actionable business recommendations"""
    
    print("\n💡 BUSINESS RECOMMENDATIONS")
    print("="*50)
    
    # 1. Operational recommendations
    peak_hours = analytics_results['hourly_stats'].nlargest(3, 'Total_Bookings').index.tolist()
    low_success_hours = analytics_results['hourly_stats'].nsmallest(3, 'Success_Rate').index.tolist()
    
    print("🚀 OPERATIONAL RECOMMENDATIONS:")
    print(f"   1. Increase driver availability during peak hours: {', '.join([f'{h:02d}:00' for h in peak_hours])}")
    print(f"   2. Focus on improving service quality during: {', '.join([f'{h:02d}:00' for h in low_success_hours])}")
    
    # 2. Revenue optimization
    best_vehicle = analytics_results['vehicle_performance']['Total_Revenue'].idxmax()
    worst_performing = analytics_results['vehicle_performance'].nsmallest(1, 'Success_Rate').index[0]
    
    print(f"\n💰 REVENUE OPTIMIZATION:")
    print(f"   1. Expand {best_vehicle} fleet - highest revenue generator")
    print(f"   2. Investigate and improve {worst_performing} service quality")
    print(f"   3. Weekend pricing strategy - bookings increase on weekends")
    
    # 3. Customer experience
    avg_rating = df['Driver_Ratings'].mean()
    low_rated_vehicles = analytics_results['vehicle_performance'][analytics_results['vehicle_performance']['Avg_Rating'] < avg_rating].index.tolist()
    
    print(f"\n👥 CUSTOMER EXPERIENCE:")
    print(f"   1. Driver training programs for vehicle types: {', '.join(low_rated_vehicles)}")
    print(f"   2. Implement loyalty programs for high-spending customers")
    print(f"   3. Address main cancellation reasons to reduce churn")
    
    # 4. Technology recommendations
    digital_payment_share = df[df['Payment_Method'].isin(['UPI', 'Card', 'Wallet'])].shape[0] / df.shape[0] * 100
    
    print(f"\n📱 TECHNOLOGY RECOMMENDATIONS:")
    print(f"   1. Current digital payment adoption: {digital_payment_share:.1f}%")
    print(f"   2. Promote digital payments with incentives")
    print(f"   3. Implement dynamic pricing based on demand patterns")
    print(f"   4. Develop predictive models for demand forecasting")

generate_business_recommendations(df, analytics_results)

# =============================================================================
# 6. DASHBOARD EXECUTION
# =============================================================================

def main_dashboard():
    """Execute the main dashboard"""
    
    print("\n🎯 GENERATING INTERACTIVE DASHBOARDS...")
    print("="*50)
    
    try:
        # Generate all visualizations
        print("📊 Creating Booking Status Charts...")
        booking_chart = create_booking_status_chart(df)
        booking_chart.show()
        
        print("💰 Creating Revenue Analysis Charts...")
        revenue_chart = create_revenue_analysis_chart(df)
        revenue_chart.show()
        
        print("⚙️ Creating Operational Metrics Charts...")
        operational_chart = create_operational_metrics_chart(df)
        operational_chart.show()
        
        print("❌ Creating Cancellation Analysis Charts...")
        cancellation_chart = create_cancellation_analysis_chart(df)
        cancellation_chart.show()
        
        print("👥 Creating Customer Insights Charts...")
        customer_chart, customer_stats = create_customer_insights_chart(df)
        customer_chart.show()
        
        print("\n✅ Dashboard Generation Complete!")
        print("📈 All interactive charts have been displayed above.")
        
        # Export summary report
        print("\n📄 SUMMARY REPORT")
        print("="*50)
        print(f"📊 Total Bookings Analyzed: {len(df):,}")
        print(f"✅ Success Rate: {(df['Booking_Status'] == 'Success').mean()*100:.1f}%")
        print(f"💰 Total Revenue: ₹{df[df['Booking_Status'] == 'Success']['Booking_Value'].sum():,.2f}")
        print(f"🚗 Most Popular Vehicle: {df['Vehicle_Type'].mode()[0]}")
        print(f"💳 Most Used Payment Method: {df['Payment_Method'].mode()[0]}")
        print(f"⭐ Average Driver Rating: {df['Driver_Ratings'].mean():.2f}")
        print(f"📍 Most Popular Pickup Location: {df['Pickup_Location'].mode()[0]}")
        
        # Top insights
        print(f"\n🔍 KEY INSIGHTS:")
        weekend_boost = (df[df['Day_of_Week'].isin(['Saturday', 'Sunday'])].shape[0] / df.shape[0]) * 100
        print(f"   • Weekend bookings account for {weekend_boost:.1f}% of total volume")
        print(f"   • Peak booking hour: {df.groupby('Hour').size().idxmax()}:00")
        print(f"   • {df['Cancelled_Rides_by_Customer'].value_counts().get('Yes', 0)} customer cancellations")
        print(f"   • Average ride distance: {df['Ride_Distance'].mean():.1f} km")
        
    except Exception as e:
        print(f"❌ Error generating dashboard: {str(e)}")
        print("Please ensure all required libraries are installed:")
        print("pip install pandas numpy matplotlib seaborn plotly")

# =============================================================================
# 7. EXPORT FUNCTIONS
# =============================================================================

def export_results(df, analytics_results):
    """Export analysis results to files"""
    
    print("\n💾 EXPORTING RESULTS...")
    print("="*50)
    
    try:
        # Export summary statistics
        summary_data = {
            'Metric': ['Total Bookings', 'Successful Bookings', 'Success Rate (%)', 
                      'Total Revenue (₹)', 'Average Booking Value (₹)', 'Average Rating'],
            'Value': [
                len(df),
                len(df[df['Booking_Status'] == 'Success']),
                (df['Booking_Status'] == 'Success').mean() * 100,
                df[df['Booking_Status'] == 'Success']['Booking_Value'].sum(),
                df[df['Booking_Status'] == 'Success']['Booking_Value'].mean(),
                df['Driver_Ratings'].mean()
            ]
        }
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_csv('ola_analysis_summary.csv', index=False)
        print("✅ Summary exported to: ola_analysis_summary.csv")
        
        # Export vehicle performance
        analytics_results['vehicle_performance'].to_csv('ola_vehicle_performance.csv')
        print("✅ Vehicle performance exported to: ola_vehicle_performance.csv")
        
        # Export hourly statistics
        analytics_results['hourly_stats'].to_csv('ola_hourly_stats.csv')
        print("✅ Hourly statistics exported to: ola_hourly_stats.csv")
        
        print("\n📁 All analysis results have been exported to CSV files.")
        
    except Exception as e:
        print(f"❌ Export error: {str(e)}")

# Execute the main dashboard
if __name__ == "__main__":
    main_dashboard()
    
    # Uncomment to export results
    # export_results(df, analytics_results)
    
    print("\n🎉 OLA DATA ANALYSIS COMPLETE!")
    print("="*50)
    print("Thank you for using the Ola Data Analysis Dashboard!")
    print("For questions or support, please refer to the documentation.")

# =============================================================================
# 8. ADDITIONAL UTILITIES
# =============================================================================

def create_kpi_summary():
    """Create a KPI summary table"""
    
    kpis = {
        'KPI': [
            'Total Bookings',
            'Success Rate',
            'Revenue (₹)',
            'Avg Booking Value (₹)',
            'Customer Cancellation Rate',
            'Driver Cancellation Rate',
            'Avg Driver Rating',
            'Most Popular Vehicle',
            'Peak Hour',
            'Weekend Share'
        ],
        'Value': [
            f"{len(df):,}",
            f"{(df['Booking_Status'] == 'Success').mean()*100:.1f}%",
            f"₹{df[df['Booking_Status'] == 'Success']['Booking_Value'].sum():,.0f}",
            f"₹{df[df['Booking_Status'] == 'Success']['Booking_Value'].mean():.0f}",
            f"{(df['Cancelled_Rides_by_Customer'] == 'Yes').mean()*100:.1f}%",
            f"{(df['Cancelled_Rides_by_Driver'] != '').mean()*100:.1f}%",
            f"{df['Driver_Ratings'].mean():.2f}/5.0",
            f"{df['Vehicle_Type'].mode()[0]}",
            f"{df.groupby('Hour').size().idxmax()}:00",
            f"{(df['Day_of_Week'].isin(['Saturday', 'Sunday'])).mean()*100:.1f}%"
        ]
    }
    
    return pd.DataFrame(kpis)

# Display KPI Summary
print("\n📋 KPI SUMMARY TABLE")
print("="*50)
kpi_table = create_kpi_summary()
print(kpi_table.to_string(index=False))

print(f"\n🏁 Analysis Complete! Generated insights for {len(df):,} Ola bookings.")
print("📊 Interactive charts displayed above provide detailed visualizations.")
print("💡 Business recommendations provided for operational improvements.")