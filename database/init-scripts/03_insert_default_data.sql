-- Insert default user
INSERT INTO users (id, email, username, password_hash, full_name, preferences)
VALUES (
    '11111111-1111-1111-1111-111111111111',
    'admin@aimemoryos.com',
    'admin',
    '$2b$12$B8VNg9iE8ENoZPXP4Zyn.OJz1P/1oI9S8pYU8iIs4aQ7M6DZ/2h8S',
    'Admin User',
    '{"theme": "dark", "notifications": true}'::jsonb
);

-- Insert default categories
INSERT INTO memories (id, content, category, importance, status)
VALUES 
    ('22222222-2222-2222-2222-222222222222', 'Welcome to AI Memory OS! This is your first memory.', 'general', 'high', 'active'),
    ('33333333-3333-3333-3333-333333333333', 'The AI Memory OS helps you store and retrieve information intelligently.', 'general', 'medium', 'active');