-- Supabase Database Schema for Skincare Product Classification
-- Run this SQL in your Supabase SQL Editor to create the required tables

-- Table for storing classified skincare products
CREATE TABLE IF NOT EXISTS skincare_products_classified (
    id SERIAL PRIMARY KEY,
    product_id INTEGER UNIQUE NOT NULL,
    product_name VARCHAR(255) NOT NULL,
    skin_type VARCHAR(50),
    price DECIMAL(10,2),
    brand VARCHAR(100),
    price_category VARCHAR(50),
    product_category VARCHAR(50),
    age_group VARCHAR(50),
    ingredients_focus VARCHAR(100),
    usage_time VARCHAR(50),
    classification_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    processing_status VARCHAR(20) DEFAULT 'completed',
    error_message TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Table for logging workflow executions
CREATE TABLE IF NOT EXISTS processing_logs (
    id SERIAL PRIMARY KEY,
    workflow_execution_id VARCHAR(100) UNIQUE NOT NULL,
    source_type VARCHAR(50),
    total_products INTEGER DEFAULT 0,
    successful_count INTEGER DEFAULT 0,
    failed_count INTEGER DEFAULT 0,
    execution_timestamp TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    summary JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_skincare_products_product_id ON skincare_products_classified(product_id);
CREATE INDEX IF NOT EXISTS idx_skincare_products_brand ON skincare_products_classified(brand);
CREATE INDEX IF NOT EXISTS idx_skincare_products_price_category ON skincare_products_classified(price_category);
CREATE INDEX IF NOT EXISTS idx_skincare_products_product_category ON skincare_products_classified(product_category);
CREATE INDEX IF NOT EXISTS idx_skincare_products_skin_type ON skincare_products_classified(skin_type);
CREATE INDEX IF NOT EXISTS idx_skincare_products_timestamp ON skincare_products_classified(classification_timestamp);

CREATE INDEX IF NOT EXISTS idx_processing_logs_execution_id ON processing_logs(workflow_execution_id);
CREATE INDEX IF NOT EXISTS idx_processing_logs_source_type ON processing_logs(source_type);
CREATE INDEX IF NOT EXISTS idx_processing_logs_timestamp ON processing_logs(execution_timestamp);

-- Create updated_at trigger function for automatic timestamp updates
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Apply trigger to skincare_products_classified table
DROP TRIGGER IF EXISTS update_skincare_products_updated_at ON skincare_products_classified;
CREATE TRIGGER update_skincare_products_updated_at
    BEFORE UPDATE ON skincare_products_classified
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- Enable Row Level Security (RLS) - optional but recommended
ALTER TABLE skincare_products_classified ENABLE ROW LEVEL SECURITY;
ALTER TABLE processing_logs ENABLE ROW LEVEL SECURITY;

-- Create policies for RLS (adjust based on your authentication needs)
-- These policies allow all operations for authenticated users
-- You may want to customize these based on your specific requirements

CREATE POLICY "Allow all operations for authenticated users" ON skincare_products_classified
    FOR ALL USING (auth.uid() IS NOT NULL);

CREATE POLICY "Allow all operations for authenticated users" ON processing_logs
    FOR ALL USING (auth.uid() IS NOT NULL);

-- For public access (if your n8n workflows use anon key), you may need these policies instead:
-- CREATE POLICY "Allow public read access" ON skincare_products_classified FOR SELECT USING (true);
-- CREATE POLICY "Allow public insert access" ON skincare_products_classified FOR INSERT WITH CHECK (true);
-- CREATE POLICY "Allow public update access" ON skincare_products_classified FOR UPDATE USING (true);

-- CREATE POLICY "Allow public insert access" ON processing_logs FOR INSERT WITH CHECK (true);

-- Optional: Create a view for easy querying of classification statistics
CREATE OR REPLACE VIEW classification_statistics AS
SELECT 
    product_category,
    price_category,
    skin_type,
    age_group,
    brand,
    COUNT(*) as product_count,
    AVG(price) as avg_price,
    MIN(price) as min_price,
    MAX(price) as max_price,
    COUNT(CASE WHEN processing_status = 'completed' THEN 1 END) as successful_classifications,
    COUNT(CASE WHEN processing_status = 'error' THEN 1 END) as failed_classifications
FROM skincare_products_classified
GROUP BY product_category, price_category, skin_type, age_group, brand
ORDER BY product_count DESC;

-- Sample data insert (using your provided example data)
INSERT INTO skincare_products_classified (
    product_id, product_name, skin_type, price, brand, 
    price_category, product_category, age_group, ingredients_focus, usage_time
) VALUES 
    (1, 'Hydrating Cream', 'Dry', 200.00, 'GlowCare', 'mid-range', 'moisturizer', 'all_ages', 'hydrating', 'both'),
    (2, 'Oil Control Gel', 'Oily', 180.00, 'PureSkin', 'mid-range', 'cleanser', 'teen', 'clarifying', 'both'),
    (3, 'SPF 50 Sunscreen', 'Combination', 250.00, 'SunShield', 'premium', 'sunscreen', 'all_ages', 'protective', 'morning'),
    (4, 'Vitamin C Serum', 'All', 300.00, 'BrightTone', 'premium', 'treatment', 'young_adult', 'brightening', 'morning'),
    (5, 'Night Repair Mask', 'Dry', 220.00, 'GlowCare', 'mid-range', 'treatment', 'mature', 'anti-aging', 'evening')
ON CONFLICT (product_id) DO UPDATE SET
    product_name = EXCLUDED.product_name,
    skin_type = EXCLUDED.skin_type,
    price = EXCLUDED.price,
    brand = EXCLUDED.brand,
    price_category = EXCLUDED.price_category,
    product_category = EXCLUDED.product_category,
    age_group = EXCLUDED.age_group,
    ingredients_focus = EXCLUDED.ingredients_focus,
    usage_time = EXCLUDED.usage_time,
    updated_at = NOW();
