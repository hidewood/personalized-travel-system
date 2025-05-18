-- 添加测试用户和浏览历史数据
-- 此脚本用于创建测试数据，以便测试相似用户、协同过滤和基于内容的推荐功能

-- 添加测试用户
INSERT INTO users (username, email, password, avatar) VALUES
('user1', 'user1@example.com', 'password123', 'default_avatar.jpg'),
('user2', 'user2@example.com', 'password123', 'default_avatar.jpg'),
('user3', 'user3@example.com', 'password123', 'default_avatar.jpg'),
('user4', 'user4@example.com', 'password123', 'default_avatar.jpg'),
('user5', 'user5@example.com', 'password123', 'default_avatar.jpg'),
('user6', 'user6@example.com', 'password123', 'default_avatar.jpg'),
('user7', 'user7@example.com', 'password123', 'default_avatar.jpg'),
('user8', 'user8@example.com', 'password123', 'default_avatar.jpg'),
('user9', 'user9@example.com', 'password123', 'default_avatar.jpg'),
('user10', 'user10@example.com', 'password123', 'default_avatar.jpg');

-- 添加浏览历史记录 (user1 - 喜欢学校类型的地点)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(1, 1, NOW()), -- 北京大学
(1, 1, NOW() - INTERVAL 1 HOUR),
(1, 1, NOW() - INTERVAL 2 HOUR),
(1, 3, NOW()), -- 清华大学
(1, 3, NOW() - INTERVAL 3 HOUR),
(1, 5, NOW()), -- 复旦大学
(1, 7, NOW()), -- 上海交通大学
(1, 9, NOW()); -- 南京大学

-- 添加浏览历史记录 (user2 - 喜欢景点类型的地点)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(2, 2, NOW()), -- 故宫博物院
(2, 2, NOW() - INTERVAL 1 HOUR),
(2, 2, NOW() - INTERVAL 2 HOUR),
(2, 4, NOW()), -- 颐和园
(2, 4, NOW() - INTERVAL 3 HOUR),
(2, 6, NOW()), -- 外滩
(2, 8, NOW()), -- 西湖
(2, 10, NOW()); -- 夫子庙

-- 添加浏览历史记录 (user3 - 混合喜好，偏向学校)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(3, 1, NOW()), -- 北京大学
(3, 3, NOW()), -- 清华大学
(3, 5, NOW()), -- 复旦大学
(3, 2, NOW()), -- 故宫博物院
(3, 4, NOW()); -- 颐和园

-- 添加浏览历史记录 (user4 - 混合喜好，偏向景点)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(4, 2, NOW()), -- 故宫博物院
(4, 4, NOW()), -- 颐和园
(4, 6, NOW()), -- 外滩
(4, 1, NOW()), -- 北京大学
(4, 3, NOW()); -- 清华大学

-- 添加浏览历史记录 (user5 - 喜欢北京的地点)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(5, 1, NOW()), -- 北京大学
(5, 2, NOW()), -- 故宫博物院
(5, 3, NOW()), -- 清华大学
(5, 4, NOW()); -- 颐和园

-- 添加浏览历史记录 (user6 - 喜欢上海的地点)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(6, 5, NOW()), -- 复旦大学
(6, 6, NOW()), -- 外滩
(6, 7, NOW()); -- 上海交通大学

-- 添加浏览历史记录 (user7 - 喜欢杭州和南京的地点)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(7, 8, NOW()), -- 西湖
(7, 9, NOW()), -- 南京大学
(7, 10, NOW()); -- 夫子庙

-- 添加浏览历史记录 (user8 - 与user1相似，喜欢学校)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(8, 1, NOW()), -- 北京大学
(8, 3, NOW()), -- 清华大学
(8, 5, NOW()), -- 复旦大学
(8, 7, NOW()); -- 上海交通大学

-- 添加浏览历史记录 (user9 - 与user2相似，喜欢景点)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(9, 2, NOW()), -- 故宫博物院
(9, 4, NOW()), -- 颐和园
(9, 6, NOW()), -- 外滩
(9, 8, NOW()); -- 西湖

-- 添加浏览历史记录 (user10 - 少量数据)
INSERT INTO location_browse_history (user_id, location_id, browse_time) VALUES
(10, 1, NOW()), -- 北京大学
(10, 2, NOW()); -- 故宫博物院

-- 更新浏览计数表
INSERT INTO location_browse_counts (user_id, location_id, count)
SELECT user_id, location_id, COUNT(*) as count
FROM location_browse_history
GROUP BY user_id, location_id
ON DUPLICATE KEY UPDATE count = VALUES(count);

-- 更新地点热度
UPDATE locations l
SET popularity = (
    SELECT COUNT(*) 
    FROM location_browse_history lbh 
    WHERE lbh.location_id = l.location_id
);
