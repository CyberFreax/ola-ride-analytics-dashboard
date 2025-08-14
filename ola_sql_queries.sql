-- Ola Dataset Analysis - SQL Queries
-- Database Setup and Table Creation

-- Create database
CREATE DATABASE IF NOT EXISTS OlaDB;
USE OlaDB;

-- Create the main booking table
CREATE TABLE IF NOT EXISTS ola_booking_table (
    Date DATE,
    Time TIME,
    Booking_ID VARCHAR(15) PRIMARY KEY,
    Booking_Status VARCHAR(50),
    Customer_ID VARCHAR(20),
    Vehicle_Type VARCHAR(50),
    Pickup_Location VARCHAR(100),
    Drop_Location VARCHAR(100),
    `Avg VTAT` DECIMAL(5,2),
    `Avg CTAT` DECIMAL(5,2),
    `Cancelled Rides by Customer` VARCHAR(10),
    `Reason for Cancelling by Customer` TEXT,
    `Cancelled Rides by Driver` VARCHAR(100),
    `Incomplete Rides` VARCHAR(10),
    `Incomplete Rides Reason` TEXT,
    Booking_Value DECIMAL(10,2),
    Payment_Method VARCHAR(20),
    Ride_Distance DECIMAL(8,2),
    Driver_Ratings DECIMAL(3,2),
    Customer_Rating DECIMAL(3,2)
);

-- ===========================
-- EXPLORATORY DATA ANALYSIS
-- ===========================

-- Query 1: Retrieve all successful bookings
SELECT * FROM ola_booking_table 
WHERE Booking_Status = 'Success';

-- Query 2: Find the average ride distance for each vehicle type
SELECT 
    Vehicle_Type, 
    AVG(Ride_Distance) as avg_distance,
    COUNT(*) as total_rides
FROM ola_booking_table 
GROUP BY Vehicle_Type
ORDER BY avg_distance DESC;

-- Query 3: Get the total number of cancelled rides by customers
SELECT COUNT(*) as customer_cancelled_rides
FROM ola_booking_table 
WHERE `Cancelled Rides by Customer` = 'Yes';

-- Query 4: List the top 5 customers who booked the highest number of rides
SELECT 
    Customer_ID, 
    COUNT(Booking_ID) as total_rides,
    SUM(Booking_Value) as total_spent
FROM ola_booking_table
GROUP BY Customer_ID
ORDER BY total_rides DESC
LIMIT 5;

-- Query 5: Get the number of rides cancelled by drivers due to personal and car-related issues
SELECT COUNT(*) as driver_cancelled_personal_car
FROM ola_booking_table
WHERE `Cancelled Rides by Driver` = 'Personal & Car related issue';

-- Query 6: Find the maximum and minimum driver ratings for Prime Sedan bookings
SELECT 
    MAX(Driver_Ratings) as max_rating, 
    MIN(Driver_Ratings) as min_rating,
    AVG(Driver_Ratings) as avg_rating
FROM ola_booking_table
WHERE Vehicle_Type = 'Prime Sedan';

-- Query 7: Retrieve all rides where payment was made using UPI
SELECT * FROM ola_booking_table 
WHERE Payment_Method = 'UPI';

-- Query 8: Find the average customer rating per vehicle type
SELECT 
    Vehicle_Type, 
    AVG(Customer_Rating) as avg_customer_rating,
    COUNT(*) as total_rides
FROM ola_booking_table
GROUP BY Vehicle_Type
ORDER BY avg_customer_rating DESC;

-- Query 9: Calculate the total booking value of rides completed successfully
SELECT 
    SUM(Booking_Value) as total_successful_value,
    COUNT(*) as successful_rides,
    AVG(Booking_Value) as avg_booking_value
FROM ola_booking_table 
WHERE Booking_Status = 'Success';

-- Query 10: List all incomplete rides along with the reason
SELECT 
    Booking_ID, 
    `Incomplete Rides Reason`,
    Vehicle_Type,
    Booking_Value
FROM ola_booking_table 
WHERE `Incomplete Rides` = 'Yes';

-- ===========================
-- ADVANCED ANALYTICS QUERIES
-- ===========================

-- Query 11: Booking trends by day of week
SELECT 
    DAYNAME(Date) as day_of_week,
    COUNT(*) as total_bookings,
    SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) as successful_bookings,
    ROUND(SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as success_rate
FROM ola_booking_table
GROUP BY DAYNAME(Date), DAYOFWEEK(Date)
ORDER BY DAYOFWEEK(Date);

-- Query 12: Peak booking hours analysis
SELECT 
    HOUR(Time) as booking_hour,
    COUNT(*) as total_bookings,
    AVG(Booking_Value) as avg_booking_value
FROM ola_booking_table
GROUP BY HOUR(Time)
ORDER BY total_bookings DESC;

-- Query 13: Payment method analysis with revenue
SELECT 
    Payment_Method,
    COUNT(*) as total_transactions,
    SUM(Booking_Value) as total_revenue,
    AVG(Booking_Value) as avg_transaction_value,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ola_booking_table), 2) as percentage_share
FROM ola_booking_table
WHERE Booking_Status = 'Success'
GROUP BY Payment_Method
ORDER BY total_revenue DESC;

-- Query 14: Cancellation analysis by reasons
SELECT 
    `Reason for Cancelling by Customer` as cancellation_reason,
    COUNT(*) as frequency,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ola_booking_table WHERE `Cancelled Rides by Customer` = 'Yes'), 2) as percentage
FROM ola_booking_table
WHERE `Cancelled Rides by Customer` = 'Yes' 
    AND `Reason for Cancelling by Customer` IS NOT NULL
GROUP BY `Reason for Cancelling by Customer`
ORDER BY frequency DESC;

-- Query 15: Driver cancellation analysis
SELECT 
    `Cancelled Rides by Driver` as driver_cancellation_reason,
    COUNT(*) as frequency,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ola_booking_table WHERE `Cancelled Rides by Driver` IS NOT NULL), 2) as percentage
FROM ola_booking_table
WHERE `Cancelled Rides by Driver` IS NOT NULL 
    AND `Cancelled Rides by Driver` != ''
GROUP BY `Cancelled Rides by Driver`
ORDER BY frequency DESC;

-- Query 16: Location-wise booking analysis (Top pickup locations)
SELECT 
    Pickup_Location,
    COUNT(*) as total_bookings,
    SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) as successful_bookings,
    AVG(Booking_Value) as avg_booking_value,
    AVG(Ride_Distance) as avg_ride_distance
FROM ola_booking_table
GROUP BY Pickup_Location
ORDER BY total_bookings DESC
LIMIT 10;

-- Query 17: Rating analysis for service quality
SELECT 
    CASE 
        WHEN Driver_Ratings >= 4.5 THEN 'Excellent (4.5+)'
        WHEN Driver_Ratings >= 4.0 THEN 'Good (4.0-4.4)'
        WHEN Driver_Ratings >= 3.5 THEN 'Average (3.5-3.9)'
        WHEN Driver_Ratings >= 3.0 THEN 'Below Average (3.0-3.4)'
        ELSE 'Poor (<3.0)'
    END as rating_category,
    COUNT(*) as ride_count,
    AVG(Booking_Value) as avg_booking_value,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM ola_booking_table WHERE Driver_Ratings IS NOT NULL), 2) as percentage
FROM ola_booking_table
WHERE Driver_Ratings IS NOT NULL
GROUP BY rating_category
ORDER BY AVG(Driver_Ratings) DESC;

-- Query 18: Distance-based pricing analysis
SELECT 
    CASE 
        WHEN Ride_Distance < 5 THEN 'Short (0-5 km)'
        WHEN Ride_Distance < 10 THEN 'Medium (5-10 km)'
        WHEN Ride_Distance < 20 THEN 'Long (10-20 km)'
        ELSE 'Very Long (20+ km)'
    END as distance_category,
    COUNT(*) as ride_count,
    AVG(Booking_Value) as avg_fare,
    AVG(Booking_Value / Ride_Distance) as avg_rate_per_km
FROM ola_booking_table
WHERE Ride_Distance > 0 AND Booking_Status = 'Success'
GROUP BY distance_category
ORDER BY AVG(Ride_Distance);

-- Query 19: Vehicle utilization and performance
SELECT 
    Vehicle_Type,
    COUNT(*) as total_bookings,
    SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) as successful_rides,
    ROUND(SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as success_rate,
    AVG(Driver_Ratings) as avg_driver_rating,
    SUM(Booking_Value) as total_revenue
FROM ola_booking_table
GROUP BY Vehicle_Type
ORDER BY total_revenue DESC;

-- Query 20: Monthly trend analysis (if data spans multiple months)
SELECT 
    DATE_FORMAT(Date, '%Y-%m') as month,
    COUNT(*) as total_bookings,
    SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) as successful_bookings,
    SUM(Booking_Value) as total_revenue,
    AVG(Driver_Ratings) as avg_rating
FROM ola_booking_table
GROUP BY DATE_FORMAT(Date, '%Y-%m')
ORDER BY month;

-- ===========================
-- BUSINESS INTELLIGENCE VIEWS
-- ===========================

-- Create view for daily summary
CREATE VIEW daily_summary AS
SELECT 
    Date,
    COUNT(*) as total_bookings,
    SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) as successful_bookings,
    SUM(CASE WHEN `Cancelled Rides by Customer` = 'Yes' THEN 1 ELSE 0 END) as customer_cancellations,
    SUM(CASE WHEN `Cancelled Rides by Driver` IS NOT NULL AND `Cancelled Rides by Driver` != '' THEN 1 ELSE 0 END) as driver_cancellations,
    SUM(CASE WHEN `Incomplete Rides` = 'Yes' THEN 1 ELSE 0 END) as incomplete_rides,
    SUM(Booking_Value) as total_revenue,
    AVG(Driver_Ratings) as avg_driver_rating,
    AVG(Customer_Rating) as avg_customer_rating
FROM ola_booking_table
GROUP BY Date
ORDER BY Date;

-- Create view for vehicle performance
CREATE VIEW vehicle_performance AS
SELECT 
    Vehicle_Type,
    COUNT(*) as total_bookings,
    SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) as successful_rides,
    ROUND(SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as success_rate,
    AVG(Booking_Value) as avg_booking_value,
    SUM(Booking_Value) as total_revenue,
    AVG(Ride_Distance) as avg_distance,
    AVG(Driver_Ratings) as avg_driver_rating,
    AVG(Customer_Rating) as avg_customer_rating
FROM ola_booking_table
GROUP BY Vehicle_Type;

-- ===========================
-- DATA VALIDATION QUERIES
-- ===========================

-- Check data quality and constraints
SELECT 
    'Total Records' as metric,
    COUNT(*) as value
FROM ola_booking_table

UNION ALL

SELECT 
    'Success Rate (%)',
    ROUND(SUM(CASE WHEN Booking_Status = 'Success' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM ola_booking_table

UNION ALL

SELECT 
    'Customer Cancellation Rate (%)',
    ROUND(SUM(CASE WHEN `Cancelled Rides by Customer` = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM ola_booking_table

UNION ALL

SELECT 
    'Driver Cancellation Rate (%)',
    ROUND(SUM(CASE WHEN `Cancelled Rides by Driver` IS NOT NULL AND `Cancelled Rides by Driver` != '' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM ola_booking_table

UNION ALL

SELECT 
    'Incomplete Ride Rate (%)',
    ROUND(SUM(CASE WHEN `Incomplete Rides` = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2)
FROM ola_booking_table;