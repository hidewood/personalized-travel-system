/*
 Navicat Premium Data Transfer

 Source Server         : localhost_3306
 Source Server Type    : MySQL
 Source Server Version : 80300 (8.3.0)
 Source Host           : localhost:3306
 Source Schema         : study_tour_system

 Target Server Type    : MySQL
 Target Server Version : 80300 (8.3.0)
 File Encoding         : 65001

 Date: 26/06/2024 19:35:52
*/

-- 创建数据库（如果不存在）
CREATE DATABASE IF NOT EXISTS `study_tour_system` DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;

-- 使用数据库
USE `study_tour_system`;

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for article_comments
-- ----------------------------
DROP TABLE IF EXISTS `article_comments`;
CREATE TABLE `article_comments` (
  `comment_id` int NOT NULL AUTO_INCREMENT,
  `article_id` int NOT NULL,
  `user_id` int NOT NULL,
  `content` text NOT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`comment_id`),
  KEY `article_id` (`article_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `article_comments_ibfk_1` FOREIGN KEY (`article_id`) REFERENCES `articles` (`article_id`),
  CONSTRAINT `article_comments_ibfk_2` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of article_comments
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for article_scores
-- ----------------------------
DROP TABLE IF EXISTS `article_scores`;
CREATE TABLE `article_scores` (
  `user_id` int NOT NULL,
  `article_id` int NOT NULL,
  `score` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`user_id`,`article_id`),
  KEY `article_id` (`article_id`),
  CONSTRAINT `article_scores_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `article_scores_ibfk_2` FOREIGN KEY (`article_id`) REFERENCES `articles` (`article_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of article_scores
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for articles
-- ----------------------------
DROP TABLE IF EXISTS `articles`;
CREATE TABLE `articles` (
  `article_id` int NOT NULL AUTO_INCREMENT,
  `title` varchar(255) NOT NULL,
  `location` varchar(255) DEFAULT NULL,
  `content` blob NOT NULL,
  `huffman_codes` text,
  `popularity` int DEFAULT '0',
  `evaluation` double DEFAULT '0',
  `user_id` int NOT NULL,
  `image_url` varchar(255) DEFAULT NULL,
  `video_url` varchar(255) DEFAULT NULL,
  `image_url_2` varchar(255) DEFAULT NULL,
  `image_url_3` varchar(255) DEFAULT NULL,
  `image_url_4` varchar(255) DEFAULT NULL,
  `image_url_5` varchar(255) DEFAULT NULL,
  `image_url_6` varchar(255) DEFAULT NULL,
  `video_url_2` varchar(255) DEFAULT NULL,
  `video_url_3` varchar(255) DEFAULT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  `updated_at` datetime DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`article_id`),
  KEY `user_id` (`user_id`),
  CONSTRAINT `articles_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of articles
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for edges
-- ----------------------------
DROP TABLE IF EXISTS `edges`;
CREATE TABLE `edges` (
  `edge_id` int NOT NULL AUTO_INCREMENT,
  `src_id` int DEFAULT NULL,
  `dest_id` int DEFAULT NULL,
  `weight` int DEFAULT NULL,
  `crowding` double DEFAULT NULL,
  `is_rideable` bit(1) DEFAULT NULL,
  `f7` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`edge_id`) USING BTREE
) ENGINE=InnoDB AUTO_INCREMENT=3060 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of edges
-- ----------------------------
BEGIN;
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2732, 1, 91, 20, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2733, 2, 7, 44, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2734, 2, 11, 126, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2735, 2, 46, 10, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2736, 2, 48, 54, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2737, 2, 49, 138, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2738, 2, 78, 183, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2739, 2, 89, 84, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2740, 2, 91, 84, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2741, 3, 36, 59, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2742, 3, 85, 17, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2743, 4, 5, 16, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2744, 4, 9, 79, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2745, 4, 74, 133, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2746, 4, 86, 34, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2747, 5, 9, 95, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2748, 5, 74, 149, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2749, 5, 86, 50, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2750, 6, 7, 44, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2751, 6, 10, 82, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2752, 6, 76, 139, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2753, 6, 88, 40, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2754, 7, 8, 110, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2755, 7, 11, 82, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2756, 7, 48, 10, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2757, 7, 49, 94, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2758, 7, 78, 139, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2759, 7, 89, 40, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2760, 8, 12, 82, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2761, 8, 16, 474, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2762, 8, 34, 483, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2763, 8, 50, 72, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2764, 8, 58, 239, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2765, 8, 59, 75, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2766, 8, 80, 139, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2767, 8, 90, 40, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2768, 8, 97, 328, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2769, 8, 107, 443, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2770, 8, 108, 44, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2771, 9, 74, 54, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2772, 9, 86, 45, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2773, 10, 11, 44, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2774, 10, 76, 57, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2775, 10, 88, 42, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2776, 11, 12, 110, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2777, 11, 48, 72, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2778, 11, 49, 12, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2779, 11, 78, 57, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2780, 11, 89, 42, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2781, 12, 16, 392, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2782, 12, 34, 401, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2783, 12, 50, 10, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2784, 12, 58, 157, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2785, 12, 59, 157, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2786, 12, 80, 57, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2787, 12, 90, 42, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2788, 12, 97, 246, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2789, 12, 107, 361, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2790, 12, 108, 126, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2791, 13, 62, 83, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2792, 13, 73, 42, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2793, 13, 94, 147, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2794, 14, 43, 30, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2795, 14, 47, 46, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2796, 14, 93, 32, 0.8, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2797, 15, 65, 87, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2798, 15, 93, 127, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2799, 16, 34, 9, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2800, 16, 50, 402, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2801, 16, 58, 235, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2802, 16, 59, 549, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2803, 16, 80, 335, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2804, 16, 90, 434, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2805, 16, 97, 146, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2806, 16, 107, 31, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2807, 16, 108, 518, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2808, 17, 18, 198, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2809, 17, 60, 334, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2810, 17, 81, 98, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2811, 17, 92, 85, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2812, 17, 99, 287, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2813, 17, 102, 380, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2814, 18, 19, 60, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2816, 18, 60, 136, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2817, 18, 81, 100, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2818, 18, 92, 283, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2819, 18, 99, 89, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2820, 18, 102, 182, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2821, 19, 21, 54, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2822, 19, 70, 149, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2823, 19, 109, 100, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2824, 19, 0, 283, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2825, 20, 21, 193, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2826, 20, 26, 107, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2827, 20, 28, 300, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2828, 20, 64, 90, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2829, 20, 71, 338, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2830, 20, 82, 93, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2831, 20, 100, 282, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2832, 20, 103, 375, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2833, 21, 28, 107, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2834, 21, 64, 283, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2835, 21, 71, 145, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2836, 21, 82, 100, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2837, 21, 100, 89, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2838, 21, 103, 182, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2839, 22, 74, 24, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2840, 22, 75, 28, 1, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2841, 23, 24, 6, 0.8, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2842, 23, 95, 35, 0.8, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2843, 24, 96, 37, 0.8, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2844, 25, 56, 22, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2845, 25, 57, 35, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2846, 26, 45, 160, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2847, 26, 54, 90, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2848, 26, 63, 330, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2849, 26, 83, 93, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2850, 26, 101, 282, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2851, 26, 104, 375, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2852, 27, 79, 89, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2853, 28, 64, 390, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2854, 28, 71, 38, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2855, 28, 82, 207, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2856, 28, 100, 18, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2857, 28, 103, 75, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2861, 29, 56, 45, 0.5, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2862, 29, 67, 17, 0.5, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2867, 30, 86, 22, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2868, 30, 87, 30, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2869, 31, 85, 22, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2870, 31, 86, 20, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2871, 32, 96, 60, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2872, 32, 97, 56, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2873, 33, 98, 81, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2874, 34, 50, 411, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2875, 34, 58, 244, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2876, 34, 59, 558, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2877, 34, 80, 344, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2878, 34, 90, 443, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2879, 34, 97, 155, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2880, 34, 107, 40, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2881, 34, 108, 527, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2882, 35, 102, 59, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2883, 35, 103, 55, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2884, 36, 85, 76, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2885, 37, 41, 61, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2886, 37, 72, 15, 1, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2887, 37, 73, 63, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2888, 37, 84, 99, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2889, 38, 83, 25, 1, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2890, 39, 55, 33, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2891, 39, 108, 65, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2892, 40, 44, 32, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2893, 40, 61, 191, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2894, 40, 77, 329, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2895, 40, 96, 140, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2896, 40, 105, 276, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2897, 40, 106, 25, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2898, 41, 84, 38, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2899, 42, 46, 60, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2900, 42, 108, 40, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2901, 44, 61, 223, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2902, 44, 77, 361, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2903, 44, 96, 172, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2904, 44, 105, 308, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2905, 44, 106, 57, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2906, 45, 54, 250, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2907, 45, 63, 170, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2908, 45, 83, 67, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2909, 45, 101, 122, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2910, 45, 104, 215, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2911, 48, 49, 84, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2912, 48, 78, 129, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2913, 48, 89, 30, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2914, 49, 78, 45, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2915, 49, 89, 54, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2916, 50, 58, 167, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2917, 50, 59, 147, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2918, 50, 80, 67, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2919, 50, 90, 32, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2920, 50, 97, 256, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2921, 50, 107, 371, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2922, 50, 108, 116, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2923, 51, 52, 32, 0.5, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2926, 51, 67, 5, 0.5, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2931, 52, 53, 18, 0.5, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2943, 53, 95, 19, 0.5, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2944, 54, 63, 420, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2945, 54, 64, 107, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2946, 54, 83, 183, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2947, 54, 101, 372, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2948, 54, 104, 465, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2949, 55, 92, 18, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2951, 56, 75, 53, 0.5, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2955, 57, 105, 21, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2956, 58, 59, 314, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2957, 58, 80, 100, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2958, 58, 90, 199, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2959, 58, 97, 89, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2960, 58, 107, 204, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2961, 58, 108, 283, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2962, 59, 80, 214, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2963, 59, 90, 115, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2964, 59, 97, 403, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2965, 59, 107, 518, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2966, 59, 108, 31, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2967, 60, 81, 236, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2968, 60, 92, 419, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2969, 60, 99, 47, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2970, 60, 102, 46, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2971, 61, 77, 138, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2972, 61, 96, 51, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2973, 61, 105, 85, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2974, 61, 106, 166, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2975, 62, 73, 125, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2976, 62, 94, 64, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2977, 63, 83, 237, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2978, 63, 101, 48, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2979, 63, 104, 45, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2980, 64, 71, 428, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2981, 64, 82, 183, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2982, 64, 100, 372, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2983, 64, 103, 465, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2984, 64, 0, 54, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2985, 65, 93, 40, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2986, 66, 76, 22, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2987, 66, 77, 16, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2992, 68, 78, 18, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2993, 68, 79, 35, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2994, 69, 79, 32, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2995, 69, 80, 25, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2996, 70, 109, 49, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2997, 70, 0, 134, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2998, 71, 82, 245, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (2999, 71, 100, 56, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3000, 71, 103, 37, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3001, 73, 74, 18, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3002, 73, 94, 189, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3003, 74, 86, 99, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3004, 75, 76, 40, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3005, 75, 87, 99, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3008, 76, 88, 99, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3009, 77, 78, 6, 0.8, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3010, 77, 96, 189, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3011, 77, 105, 53, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3012, 77, 106, 304, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3013, 78, 89, 99, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3014, 80, 81, 116, 1, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3015, 80, 90, 99, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3016, 80, 97, 189, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3017, 80, 107, 304, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3018, 80, 108, 183, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3019, 81, 92, 183, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3020, 81, 99, 189, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3021, 81, 102, 282, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3022, 81, 109, 60, 1, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3023, 82, 83, 107, 1, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3024, 82, 100, 189, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3025, 82, 103, 282, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3026, 82, 109, 54, 1, 1, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3027, 83, 101, 189, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3028, 83, 104, 282, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3029, 84, 85, 39, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3030, 87, 88, 40, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3031, 87, 91, 84, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3033, 88, 89, 44, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3034, 89, 90, 110, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3035, 90, 97, 288, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3036, 90, 107, 403, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3037, 90, 108, 84, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3039, 92, 99, 372, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3040, 92, 102, 465, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3041, 92, 0, 60, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3042, 93, 94, 4, 0.8, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3043, 94, 95, 70, 0.8, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3044, 96, 105, 136, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3045, 96, 106, 115, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3046, 97, 98, 61, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3047, 97, 107, 168, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3048, 97, 108, 372, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3049, 98, 99, 55, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3050, 99, 100, 114, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3051, 99, 102, 93, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3052, 100, 101, 107, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3053, 100, 103, 93, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3054, 101, 104, 93, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3055, 103, 104, 107, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3056, 105, 106, 251, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3057, 106, 107, 116, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3058, 107, 108, 487, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3059, 109, 110, 173, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3060, 110, 0, 25, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3061, 110, 111, 74, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3062, 110, 92, 74, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3063, 111, 112, 74, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3064, 111, 82, 185, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3065, 111, 20, 18, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3066, 112, 83, 185, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3067, 114, 98, 50, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3068, 114, 104, 50, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3069, 114, 107, 135, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3070, 114, 64, 12, 1, 0, NULL);
INSERT INTO `edges` (`edge_id`, `src_id`, `dest_id`, `weight`, `crowding`, `is_rideable`, `f7`) VALUES (3071, 114, 33, 12, 1, 0, NULL);
COMMIT;

-- ----------------------------
-- Table structure for location_browse_counts
-- ----------------------------
DROP TABLE IF EXISTS `location_browse_counts`;
CREATE TABLE `location_browse_counts` (
  `user_id` int NOT NULL,
  `location_id` int NOT NULL,
  `count` int NOT NULL DEFAULT '0',
  PRIMARY KEY (`user_id`,`location_id`),
  KEY `idx_location_id` (`location_id`),
  CONSTRAINT `location_browse_counts_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `location_browse_counts_ibfk_2` FOREIGN KEY (`location_id`) REFERENCES `locations` (`location_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of location_browse_counts
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for locations
-- ----------------------------
DROP TABLE IF EXISTS `locations`;
CREATE TABLE `locations` (
  `location_id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `type` int NOT NULL,
  `keyword` varchar(255) DEFAULT NULL,
  `popularity` int DEFAULT '0',
  `evaluation` int DEFAULT '0',
  `image_url` varchar(255) DEFAULT '/uploads/images/default_location.jpg',
  `description` text,
  `address` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`location_id`)
) ENGINE=InnoDB AUTO_INCREMENT=202 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of locations
-- ----------------------------
BEGIN;
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (1, '清华大学', 0, '大学', 50, 1, '/uploads/locations/1_清华大学.jpg', '中国顶尖学府，理工科实力雄厚，校园环境优美。', '北京市海淀区双清路30号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (2, '北京大学', 0, '大学', 10, 4, '/uploads/locations/2_北京大学.jpg', '百年名校，人文底蕴深厚，培养了众多杰出人才。', '北京市海淀区颐和园路5号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (3, '浙江大学', 0, '大学', 34, 1, '/uploads/locations/3_浙江大学.jpg', '中国顶尖学府之一，校园风景如画，学科设置全面。', '浙江省杭州市西湖区余杭塘路866号 浙江大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (4, '上海交通大学', 0, '大学', 85, 4, '/uploads/locations/4_上海交通大学.jpg', '工科强校，科研实力雄厚，校园环境现代化。', '上海市徐汇区华山路1954号 上海交通大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (5, '复旦大学', 0, '大学', 99, 2, '/uploads/locations/5_复旦大学.jpg', '百年名校，人文底蕴深厚，培养了众多杰出人才。', '上海市杨浦区邯郸路220号(复旦大学地铁站2号口步行390米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (6, '南京大学', 0, '大学', 56, 4, '/uploads/locations/6_南京大学.jpg', '历史悠久的综合性大学，紫金山下，钟灵毓秀。', '江苏省南京市鼓楼区汉口路9号 南京大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (7, '中国科学技术大学', 0, '大学', 12, 2, '/uploads/locations/7_中国科学技术大学.jpg', '中国科学院直属高校，科研实力强，学风严谨。', '安徽省合肥市包河区金寨路96号 中国科学技术大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (8, '华中科技大学', 0, '大学', 45, 3, '/uploads/locations/8_华中科技大学.jpg', '华中地区顶尖高校，工科实力突出，校园宽广。', '湖北省武汉市洪山区珞喻路1037号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (9, '武汉大学', 0, '大学', 45, 3, '/uploads/locations/9_武汉大学.jpg', '湖北名校，环境优美，樱花盛开时美不胜收。', '湖北省武汉市武昌区珞珈山街道八一路299号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (10, '西安交通大学', 0, '大学', 12, 3, '/uploads/locations/10_西安交通大学.jpg', '西部工科强校，学科齐全，培养了众多工程人才。', '陕西省西安市碑林区咸宁西路28号 西安交通大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (11, '中山大学', 0, '大学', 67, 1, '/uploads/locations/11_中山大学.jpg', '中山大学是一所学科齐全的综合性高等学府，学术实力雄厚。', '广东省广州市海珠区新港西路157号(鹭江地铁站C口步行390米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (12, '四川大学', 0, '大学', 89, 1, '/uploads/locations/12_四川大学.jpg', '四川大学是综合实力雄厚的百年名校，学科全面，环境优美。', '四川省成都市武侯区一环路南一段24号 四川大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (13, '哈尔滨工业大学', 0, '大学', 12, 2, '/uploads/locations/13_哈尔滨工业大学.jpg', '理工强校，创新摇篮，冰城孕育科技精英。', '黑龙江省哈尔滨市南岗区西大直街92号(哈工大地铁站3号口步行250米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (14, '北京航空航天大学', 0, '大学', 34, 2, '/uploads/locations/14_北京航空航天大学.jpg', '北京航空航天大学，顶尖理工学府，培养航空航天精英。', '北京市海淀区学院路37号 北京航空航天大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (15, '东南大学', 0, '大学', 77, 3, '/uploads/locations/15_东南大学.jpg', '东南大学是一所学科齐全、实力雄厚的综合性高等学府。', '江苏省南京市六合区龙中路与古棠大道交叉口西北140米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (16, '北京理工大学', 0, '大学', 88, 3, '/uploads/locations/16_北京理工大学.jpg', '北京理工大学，理工翘楚，创新摇篮，科技报国。', '北京市海淀区北京理工大学(苏州桥地铁站C口步行390米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (17, '同济大学', 0, '大学', 99, 4, '/uploads/locations/17_同济大学.jpg', '同济大学是一所综合实力雄厚的知名高等学府。', '上海市杨浦区四平路1239号(同济大学地铁站5号口步行100米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (18, '中国人民大学', 0, '大学', 44, 4, '/uploads/locations/18_中国人民大学.jpg', '中国人民大学是一所以人文社科为主的综合性重点大学。', '北京市海淀区北三环西路辅路与中关村大街辅路交叉口西180米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (19, '北京师范大学', 0, '大学', 23, 5, '/uploads/locations/19_北京师范大学.jpg', '百年师范名校，育人为本，底蕴深厚，学科卓越。', '北京市海淀区北京市北太平庄街道新街口外大街19号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (20, '南开大学', 0, '大学', 34, 1, '/uploads/locations/20_南开大学.jpg', '南开大学，综合实力强，学术氛围浓厚，培养卓越人才。', '天津市南开区卫津路94号 南开大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (21, '天津大学', 0, '大学', 45, 1, '/uploads/locations/21_天津大学.jpg', '天津大学，理工强校，创新卓越，底蕴深厚。', '天津市南开区南丰路与湖影道交叉口南140米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (22, '山东大学', 0, '大学', 74, 1, '/uploads/locations/22_山东大学.jpg', '山东大学是一所学科门类齐全、实力雄厚的综合性高等学府。', '山东省济南市历城区山大南路27号 山东大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (23, '中南大学', 0, '大学', 42, 2, '/uploads/locations/23_中南大学.jpg', '中南大学是一所学科齐全的综合性高等学府，学术实力雄厚。', '湖南省长沙市岳麓区麓山南路605号 中南大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (24, '厦门大学', 0, '大学', 86, 2, '/uploads/locations/24_厦门大学.jpg', '厦门大学是综合实力强劲的百年名校，依山傍海环境优美。', '福建省厦门市思明区思明区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (25, '西北工业大学', 0, '大学', 35, 2, '/uploads/locations/25_西北工业大学.jpg', '西北工业大学以理工见长，培养航空航天精英人才。', '陕西省西安市碑林区劳动南路23号(西北工业大学地铁站B口旁)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (26, '华南理工大学', 0, '大学', 65, 2, '/uploads/locations/26_华南理工大学.jpg', '华南理工大学，理工科强校，创新与实践并重，培养卓越工程师。', '广东省广州市黄埔区广州华新科实业有限公司东南门旁');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (27, '吉林大学', 0, '大学', 42, 3, '/uploads/locations/27_吉林大学.jpg', '吉林大学是学科齐全的综合性高等学府，学术实力雄厚。', '吉林省长春市南关区人民大街5988号 吉林大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (28, '电子科技大学', 0, '大学', 21, 3, '/uploads/locations/28_电子科技大学.jpg', '电子科技大学是顶尖理工学府，培养电子信息科技精英。', '四川省成都市成华区一环路东一段159号电子信息产业大厦F8层');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (29, '湖南大学', 0, '大学', 15, 3, '/uploads/locations/29_湖南大学.jpg', '湖南大学是一所学科齐全的综合性高等学府，底蕴深厚。', '湖南省长沙市岳麓区登高路1号(湖南大学地铁站2号口步行310米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (30, '中国农业大学', 0, '大学', 2, 3, '/uploads/locations/30_中国农业大学.jpg', '中国农业大学专注农业科技，培养卓越农业人才。', '北京市海淀区清华东路17号 中国农业大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (31, '华东师范大学', 0, '大学', 34, 4, '/uploads/locations/31_华东师范大学.jpg', '华东师范大学，师范教育翘楚，培养卓越教师摇篮。', '上海市普陀区中山北路3663号 华东师范大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (32, '大连理工大学', 0, '大学', 15, 4, '/uploads/locations/32_大连理工大学.jpg', '大连理工大学，理工科强校，创新与实践并重。', '辽宁省大连市甘井子区凌工路2号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (33, '南方科技大学', 0, '大学', 36, 4, '/uploads/locations/33_南方科技大学.jpg', '南方科技大学是一所高起点创新型综合大学，科研实力突出。', '广东省深圳市南山区桃源街道福光社区学苑大道1088号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (34, '重庆大学', 0, '大学', 57, 4, '/uploads/locations/34_重庆大学.jpg', '重庆大学是一所学科齐全的综合类高等学府，学术实力雄厚。', '重庆市沙坪坝区沙正街174号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (35, '北京科技大学', 0, '大学', 68, 4, '/uploads/locations/35_北京科技大学.jpg', '北京科技大学，理工翘楚，创新实践并重，培育卓越科技人才。', '北京市海淀区学院路30号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (36, '南京理工大学', 0, '大学', 34, 5, '/uploads/locations/36_南京理工大学.jpg', '南京理工大学，理工强校，创新卓越，科技报国。', '江苏省南京市玄武区孝陵卫街200号南京理工大学79幢');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (37, '南京航空航天大学', 0, '大学', 78, 1, '/uploads/locations/37_南京航空航天大学.jpg', '南京航空航天大学，理工翘楚，航空特色鲜明。', '江苏省南京市江宁区将军路29号 南京航空航天大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (38, '东北大学', 0, '大学', 36, 2, '/uploads/locations/38_东北大学.jpg', '东北大学以理工见长，科研实力雄厚，培养创新人才。', '辽宁省沈阳市和平区文化路3号巷11号 东北大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (39, '西安电子科技大学', 0, '大学', 42, 1, '/uploads/locations/39_西安电子科技大学.jpg', '西安电子科技大学，理工强校，电子信息领域领先。', '陕西省西安市雁塔区太白南路2号 西安电子科技大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (40, '兰州大学', 0, '大学', 75, 2, '/uploads/locations/40_兰州大学.jpg', '兰州大学是西北顶尖综合性学府，学科全面实力雄厚。', '甘肃省兰州市城关区城关区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (41, '苏州大学', 0, '大学', 23, 2, '/uploads/locations/41_苏州大学.jpg', '苏州大学是一所学科齐全、底蕴深厚的综合性高等学府。', '江苏省苏州市相城区济学路8号 苏州大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (42, '华中农业大学', 0, '大学', 23, 3, '/uploads/locations/42_华中农业大学.jpg', '华中农业大学以农业为特色，培养卓越农业人才。', '湖北省武汉市洪山区狮子山街1号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (43, '北京交通大学', 0, '大学', 46, 2, '/uploads/locations/43_北京交通大学.jpg', '北京交通大学以理工见长，培养创新科技人才。', '北京市海淀区红果园路与知行大道交叉口东南20米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (44, '华东理工大学', 0, '大学', 27, 3, '/uploads/locations/44_华东理工大学.jpg', '华东理工大学以理工见长，培养创新科技人才。', '上海市徐汇区梅陇路130号 华东理工大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (45, '上海科技大学', 0, '大学', 89, 3, '/uploads/locations/45_上海科技大学.jpg', '上海科技大学是一所综合研究型大学，注重创新与跨学科发展。', '上海市浦东新区华夏中路393号 上海科技大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (46, '郑州大学', 0, '大学', 57, 4, '/uploads/locations/46_郑州大学.jpg', '郑州大学是河南省重点综合高校，学科全面，实力雄厚。', '河南省郑州市中原区科学大道100号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (47, '华中师范大学', 0, '大学', 12, 3, '/uploads/locations/47_华中师范大学.jpg', '华中师范大学是师范教育重镇，培养卓越教师，学术氛围浓厚。', '湖北省武汉市洪山区珞喻路152号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (48, '上海大学', 0, '大学', 9, 4, '/uploads/locations/48_上海大学.jpg', '上海大学是一所综合实力强劲的高等学府，学科门类齐全，培养全面', '上海市宝山区宝山区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (49, '哈尔滨工程大学', 0, '大学', 34, 4, '/uploads/locations/49_哈尔滨工程大学.jpg', '哈尔滨工程大学，理工强校，国防特色鲜明，培养卓越工程师。', '黑龙江省哈尔滨市南岗区南通大街145号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (50, '暨南大学', 0, '大学', 15, 5, '/uploads/locations/50_暨南大学.jpg', '暨南大学是综合实力强劲的高等学府，学科门类齐全特色鲜明。', '广东省广州市天河区黄埔大道西601暨南大学商场');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (51, '南京农业大学', 0, '大学', 61, 4, '/uploads/locations/51_南京农业大学.jpg', '南京农业大学以农业为特色，培养卓越农业科技人才。', '江苏省南京市玄武区童卫路1号 南京农业大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (52, '中国石油大学（北京）', 0, '大学', 72, 0, '/uploads/locations/52_中国石油大学（北京）.jpg', '中国石油大学（北京）以理工见长，能源特色鲜明，培养高素质工程', '北京市昌平区府学路18号 中国石油大学（北京）');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (53, '东北师范大学', 0, '大学', 43, 1, '/uploads/locations/53_东北师范大学.jpg', '东北师范大学是卓越师范教育的摇篮，培养未来教育栋梁。', '吉林省长春市南关区人民大街5268号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (54, '武汉理工大学', 0, '大学', 54, 2, '/uploads/locations/54_武汉理工大学.jpg', '武汉理工大学，理工见长，创新引领，培育卓越工程人才。', '湖北省武汉市洪山区雄楚大道258号 武汉理工大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (55, '西南交通大学', 0, '大学', 65, 1, '/uploads/locations/55_西南交通大学.jpg', '西南交通大学以理工见长，培养卓越工程技术人才。', '四川省成都市郫都区犀安路999号 西南交通大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (56, '中国矿业大学', 0, '大学', 24, 3, '/uploads/locations/56_中国矿业大学.jpg', '中国矿业大学，理工强校，能源特色鲜明，创新实践并重。', '北京市海淀区学院路丁11号中国矿业大学(北京)内');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (57, '北京邮电大学', 0, '大学', 100, 2, '/uploads/locations/57_北京邮电大学.jpg', '北京邮电大学，理工强校，信息科技领域的顶尖学府。', '北京市海淀区西土城路10号 北京邮电大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (58, '南京师范大学', 0, '大学', 57, 3, '/uploads/locations/58_南京师范大学.jpg', '百年师范名校，文理并重育英才。', '江苏省南京市栖霞区文苑路1号 南京师范大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (59, '中国地质大学（武汉）', 0, '大学', 87, 2, '/uploads/locations/59_中国地质大学（武汉）.jpg', '中国地质大学武汉以理工见长，地质学科优势突出。', '湖北省武汉市洪山区鲁磨路388号 中国地质大学（武汉）');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (60, '江南大学', 0, '大学', 11, 4, '/uploads/locations/60_江南大学.jpg', '江南大学是一所学科齐全、特色鲜明的综合性高等学府。', '江苏省无锡市滨湖区蠡湖大道1800号 江南大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (61, '河海大学', 0, '大学', 87, 3, '/uploads/locations/61_河海大学.jpg', '河海大学以理工见长，水利工程特色鲜明，培养卓越工程技术人才。', '江苏省南京市江宁区佛城西路8号 河海大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (62, '中国海洋大学', 0, '大学', 54, 4, '/uploads/locations/62_中国海洋大学.jpg', '中国海洋大学是一所以海洋为特色的综合性高等学府。', '山东省青岛市崂山区松岭路238号 中国海洋大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (63, '北京工业大学', 0, '大学', 36, 4, '/uploads/locations/63_北京工业大学.jpg', '北京工业大学以理工见长，培养创新科技人才。', '北京市朝阳区平乐园100号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (64, '北京化工大学', 0, '大学', 56, 5, '/uploads/locations/64_北京化工大学.jpg', '北京化工大学是理工强校，化工特色鲜明，科研实力雄厚。', '北京市朝阳区樱花园东街与樱花小街交叉口西南180米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (65, '西北大学', 0, '大学', 67, 4, '/uploads/locations/65_西北大学.jpg', '西北大学是一所学科齐全、实力雄厚的综合性高等学府。', '陕西省西安市碑林区太白北路229号 西北大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (66, '中国石油大学（华东）', 0, '大学', 65, 0, '/uploads/locations/66_中国石油大学（华东）.jpg', '中国石油大学（华东）是理工强校，能源特色鲜明，培养行业精英。', '北京市海淀区林业大学北路10号中国石油大学(华东)北京离退休工作办公室 中国石油大学（华东）');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (67, '陕西师范大学', 0, '大学', 53, 1, '/uploads/locations/67_陕西师范大学.jpg', '陕西师范大学，师范教育翘楚，培育桃李芬芳。', '陕西省西安市雁塔区长安南路199号 陕西师范大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (68, '深圳大学', 0, '大学', 35, 2, '/uploads/locations/68_深圳大学.jpg', '深圳大学是一所综合实力强劲的高等学府，创新氛围浓厚。', '广东省深圳市南山区南海大道3688号 深圳大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (69, '南昌大学', 0, '大学', 88, 1, '/uploads/locations/69_南昌大学.jpg', '南昌大学是江西省综合实力最强的综合性高等学府。', '江西省南昌市青山湖区北京东路339号南昌大学(青山湖校区南区)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (70, '浙江工业大学', 0, '大学', 43, 3, '/uploads/locations/70_浙江工业大学.jpg', '浙江工业大学以理工见长，培养创新人才，科技实力雄厚。', '浙江省杭州市拱墅区潮王路18号 浙江工业大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (71, '中国地质大学（北京）', 0, '大学', 23, 2, '/uploads/locations/71_中国地质大学（北京）.jpg', '中国地质大学（北京）以理工见长，地质学科优势突出。', '北京市海淀区学院路29号(学院桥地铁站A口步行250米) 中国地质大学（北京）');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (72, '西南大学', 0, '大学', 35, 4, '/uploads/locations/72_西南大学.jpg', '西南大学是学科齐全的综合性高等学府，环境优美学术氛围浓厚。', '重庆市北碚区天生路2号 西南大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (73, '福州大学', 0, '大学', 53, 2, '/uploads/locations/73_福州大学.jpg', '福州大学以理工见长，创新实践并重，培养高素质科技人才。', '福建省福州市闽侯县上街镇乌龙江北大道2号 福州大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (74, '西北农林科技大学', 0, '大学', 24, 4, '/uploads/locations/74_西北农林科技大学.jpg', '西北农林科技大学，中国农业科研教育重镇，培养农业创新人才。', '陕西省咸阳市杨陵区西农路22号 西北农林科技大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (75, '华北电力大学', 0, '大学', 42, 3, '/uploads/locations/75_华北电力大学.jpg', '华北电力大学是理工强校，电力特色鲜明，培养能源领域精英。', '北京市昌平区回龙观北农路2号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (76, '中国矿业大学', 0, '大学', 13, 5, '/uploads/locations/76_中国矿业大学.jpg', '中国矿业大学以理工见长，培养能源科技精英。', '北京市海淀区学院路丁11号中国矿业大学(北京)内');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (77, '东华大学', 0, '大学', 31, 3, '/uploads/locations/77_东华大学.jpg', '东华大学以理工见长，培养创新科技人才，学术实力雄厚。', '上海市长宁区延安西路1882号 东华大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (78, '江苏大学', 0, '大学', 34, 0, '/uploads/locations/78_江苏大学.jpg', '江苏大学是一所学科齐全的综合性高等学府。', '江苏省镇江市京口区学府路301号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (79, '华南师范大学', 0, '大学', 43, 0, '/uploads/locations/79_华南师范大学.jpg', '华南师范大学是卓越师范教育基地，培养优秀教育人才。', '广东省广州市天河区中山大道西55号 华南师范大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (80, '云南大学', 0, '大学', 25, 1, '/uploads/locations/80_云南大学.jpg', '云南大学是综合性高等学府，学科齐全环境优美。', '云南省昆明市五华区华山街道翠湖北路2号 云南大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (81, '扬州大学', 0, '大学', 52, 2, '/uploads/locations/81_扬州大学.jpg', '扬州大学是一所学科门类齐全、特色鲜明的综合性高等学府。', '江苏省扬州市邗江区华扬西路196号 扬州大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (82, '北京林业大学', 0, '大学', 19, 2, '/uploads/locations/82_北京林业大学.jpg', '北京林业大学，绿色学府，专注林业科研与人才培养。', '北京市海淀区清华东路35号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (83, '合肥工业大学', 0, '大学', 60, 2, '/uploads/locations/83_合肥工业大学.jpg', '合肥工业大学，理工见长，创新卓越，培养科技精英。', '安徽省合肥市包河区包河区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (84, '宁波大学', 0, '大学', 49, 3, '/uploads/locations/84_宁波大学.jpg', '宁波大学是一所学科门类齐全、特色鲜明的综合性高等学府。', '浙江省宁波市江北区风华路818号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (85, '南京工业大学', 0, '大学', 60, 4, '/uploads/locations/85_南京工业大学.jpg', '南京工业大学，理工见长，创新卓越，培养高素质工程人才。', '江苏省南京市鼓楼区中山北路200号 南京工业大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (86, '南京邮电大学', 0, '大学', 30, 4, '/uploads/locations/86_南京邮电大学.jpg', '南京邮电大学，理工见长，信息科技特色鲜明。', '江苏省南京市栖霞区文苑路9号(近南京财经大学仙林校区) 南京邮电大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (87, '湖南师范大学', 0, '大学', 30, 4, '/uploads/locations/87_湖南师范大学.jpg', '湖南师范大学，师范教育翘楚，人文底蕴深厚，培育卓越教师。', '湖南省长沙市岳麓区麓山路36号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (88, '长安大学', 0, '大学', 20, 1, '/uploads/locations/88_长安大学.jpg', '长安大学以理工见长，培养工程科技精英。', '陕西省西安市碑林区南二环路中段 长安大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (89, '首都师范大学', 0, '大学', 20, 1, '/uploads/locations/89_首都师范大学.jpg', '首都师范大学以师范教育为特色，培养卓越教师人才。', '北京市海淀区西三环北路105号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (90, '南京信息工程大学', 0, '大学', 50, 2, '/uploads/locations/90_南京信息工程大学.jpg', '南京信息工程大学，理工见长，气象特色鲜明。', '江苏省南京市浦口区宁六路219号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (91, '杭州电子科技大学', 0, '大学', 45, 2, '/uploads/locations/91_杭州电子科技大学.jpg', '杭州电子科技大学，理工见长，创新引领，培养科技精英。', '浙江省杭州市钱塘区6号大街(云水地铁站C口步行220米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (92, '湘潭大学', 0, '大学', 45, 3, '/uploads/locations/92_湘潭大学.jpg', '湘潭大学是一所学科齐全的综合性高等学府。', '湖南省湘潭市雨湖区北二环');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (93, '华南农业大学', 0, '大学', 54, 3, '/uploads/locations/93_华南农业大学.jpg', '华南农业大学，农业科研领先，环境优美，培养农业创新人才。', '广东省广州市天河区五山路483号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (94, '燕山大学', 0, '大学', 36, 4, '/uploads/locations/94_燕山大学.jpg', '燕山大学以理工见长，实力雄厚，培养卓越工程师人才。', '河北省秦皇岛市海港区河北大街西段438号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (95, '福建师范大学', 0, '大学', 63, 4, '/uploads/locations/95_福建师范大学.jpg', '百年师范名校，育人为本，桃李芬芳满天下。', '福建省福州市仓山区对湖街道上三路8号 福建师范大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (96, '广西大学', 0, '大学', 47, 5, '/uploads/locations/96_广西大学.jpg', '广西大学是综合性重点学府，学科齐全，环境优美，学术氛围浓厚。', '广西壮族自治区南宁市西乡塘区大学东路100号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (97, '广州大学', 0, '大学', 74, 1, '/uploads/locations/97_广州大学.jpg', '广州大学是综合性高校，学科多元，培养全面发展人才。', '广东省广州市番禺区大学城外环西路230号 广州大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (98, '河南大学', 0, '大学', 25, 1, '/uploads/locations/98_河南大学.jpg', '河南大学是一所学科门类齐全的综合性高等学府。', '河南省开封市顺河回族区内环东路北段100号 河南大学');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (99, '大连海事大学', 0, '大学', 52, 2, '/uploads/locations/99_大连海事大学.jpg', '大连海事大学是一所以航运为特色的综合性高等学府。', '辽宁省大连市甘井子区凌海路1号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (100, '武夷学院', 0, '大学', 33, 2, '/uploads/locations/100_武夷学院.jpg', '武夷学院，师范特色鲜明，山水校园育英才。', '福建省南平市武夷山市百花路358号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (101, '什刹海公园', 1, '公园', 33, 3, '/uploads/locations/101_什刹海公园.jpg', '北京著名历史文化景区，荷花盛开，古迹众多。', '北京市西城区地安门西大街49号什刹海(西北角) 什刹海公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (102, '北京野生动物园', 1, '动物园', 77, 3, '/uploads/locations/102_北京野生动物园.jpg', '自然生态环境优美，近距离观赏野生动物的乐园。', '北京市大兴区榆垡镇万亩森林内');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (103, '玉渊潭公园', 1, '公园', 47, 4, '/uploads/locations/103_玉渊潭公园.jpg', '北京著名公园，春季樱花盛开，景色宜人。', '北京市海淀区西三环中路10号玉渊潭公园内(西北角)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (104, '颐和园', 1, '公园', 21, 4, '/uploads/locations/104_颐和园.jpg', '皇家园林，建筑精美，湖光山色相映成趣。', '北京市海淀区新建宫门路19号颐和园内(东侧)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (105, '天坛公园', 1, '公园', 22, 5, '/uploads/locations/105_天坛公园.jpg', '明清皇家祭天场所，建筑宏伟壮观，历史悠久。', '北京市东城区天坛东里甲1号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (106, '恭王府博物馆', 1, '文化场所', 79, 1, '/uploads/locations/106_恭王府博物馆.jpg', '清代王府，保存完好，展示皇室生活的窗口。', '北京市西城区前海西街17号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (107, '古北水镇', 1, '古建筑', 35, 1, '/uploads/locations/107_古北水镇.jpg', '北京郊区水乡古镇，夜景迷人，长城脚下好去处。', '北京市密云区古北口镇司马台村(京承高速司马台长城出口向北2公里)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (108, '中国国家博物馆', 1, '文化场所', 53, 2, '/uploads/locations/108_中国国家博物馆.jpg', '中国规模最大的博物馆，藏品丰富多样。', '北京市东城区天桥南大街126号 中国国家博物馆');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (109, '故宫博物院', 1, '文化场所', 47, 2, '/uploads/locations/109_故宫博物院.jpg', '中国最大的古代宫殿建筑群，历史文化价值极高。', '北京市东城区景山前街4号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (110, '通州大运河森林公园', 1, '公园', 85, 3, '/uploads/locations/110_通州大运河森林公园.jpg', '水系景观优美，绿树成荫，休闲好去处。', '北京市通州区宋梁路南段大运河森林公园内(北侧) 通州大运河森林公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (111, '北京大观园', 1, '古建筑', 14, 3, '/uploads/locations/111_北京大观园.jpg', '以《红楼梦》为主题的文化园，古典园林风格。', '北京市西城区南菜园街12号北京大观园内(西南角)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (112, '八达岭长城', 1, '文物古迹', 36, 4, '/uploads/locations/112_八达岭长城.jpg', '万里长城最著名的段落，历史悠久，气势磅礴。', '北京市延庆区G6京藏高速58号出口');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (113, '国家植物园北园', 1, '文化场所', 48, 4, '/uploads/locations/113_国家植物园北园.jpg', '植物种类繁多，环境优美，科研价值高。', '北京市海淀区卧佛寺路国家植物园北园内(西侧)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (114, '北京凤凰岭景区', 1, '自然景观', 63, 5, '/uploads/locations/114_北京凤凰岭景区.jpg', '北京西郊自然风景区，登高望远，景色壮观。', '北京市海淀区苏家坨镇凤凰岭路19号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (115, '明十三陵', 1, '文物古迹', 47, 1, '/uploads/locations/115_明十三陵.jpg', '明朝十三位皇帝陵墓，建筑宏伟，历史厚重。', '北京市昌平区昌赤路十三陵镇神道景区内明十三陵·神路');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (116, '北京798艺术中心', 1, '旅游景点', 85, 1, '/uploads/locations/116_北京798艺术中心.jpg', '工厂改建的艺术区，现代艺术与工业风完美结合。', '北京市朝阳区酒仙桥路4号 北京798艺术中心');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (117, '卢沟桥', 1, '文物古迹', 69, 2, '/uploads/locations/117_卢沟桥.jpg', '抗战历史见证地，石桥古朴，历史意义深远。', '北京市丰台区射击场路15号 卢沟桥');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (118, '北宫国家森林公园', 1, '公园', 96, 2, '/uploads/locations/118_北宫国家森林公园.jpg', '北京西南郊自然保护区，森林覆盖率高，空气清新。', '北京市丰台区北宫国家森林公园梨园峡谷');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (119, '首都博物馆', 1, '文化场所', 24, 3, '/uploads/locations/119_首都博物馆.jpg', '展示北京历史文化的综合性博物馆，藏品丰富。', '北京市东城区天桥南大街126号 首都博物馆');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (120, '青龙湖公园 ', 1, '公园', 35, 3, '/uploads/locations/120_青龙湖公园.jpg', '北京郊区湖泊公园，水域宽广，环境幽静。', '北京市房山区石梯村南街28号青龙湖森林公园内(西侧) 青龙湖公园 ');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (121, '百里山水画廊', 1, '自然景观', 46, 4, '/uploads/locations/121_百里山水画廊.jpg', '百里山水画廊，风景如画，自然奇观令人流连忘返。', '北京市延庆区千家店镇百里山水画廊');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (122, '共青国家森林公园', 1, '公园', 57, 4, '/uploads/locations/122_共青国家森林公园.jpg', '共青国家森林公园，绿意盎然的城市绿肺，休闲放松的绝佳风景区。', '上海市杨浦区军工路2000号共青国家森林公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (123, '外滩', 1, '旅游景点', 75, 4, '/uploads/locations/123_外滩.jpg', '上海标志性景点，殖民建筑与现代摩天大楼交相辉映。', '上海市黄浦区中山东一路49号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (124, '上海朱家角古镇旅游区', 1, '古建筑', 34, 5, '/uploads/locations/124_上海朱家角古镇旅游区.jpg', '水乡古韵，千年风情，朱家角古镇尽显江南秀色。', '上海市青浦区翔宁浜763号上海朱家角古镇旅游区内');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (125, '世纪公园', 1, '公园', 43, 1, '/uploads/locations/125_世纪公园.jpg', '世纪公园绿意盎然，湖光山色，休闲娱乐好去处。', '北京市海淀区玉渊潭南路11号中华世纪坛公园内(西侧) 世纪公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (126, '上海野生动物园', 1, '动物园', 25, 1, '/uploads/locations/126_上海野生动物园.jpg', '上海野生动物园，亲近自然与野生动物的绝佳风景区。', '上海市浦东新区南六公路178号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (127, '滴水湖', 1, '自然景观', 52, 2, '/uploads/locations/127_滴水湖.jpg', '滴水湖风景区，碧波荡漾，景色宜人，休闲胜地。', '上海市浦东新区南汇新城镇环湖西一路');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (128, '上海海昌海洋公园', 1, '公园', 28, 2, '/uploads/locations/128_上海海昌海洋公园.jpg', '上海海昌海洋公园，海洋奇观与欢乐体验的完美结合。', '上海市浦东新区南汇新城镇银飞路166号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (129, '上海欢乐谷', 1, '游乐园', 82, 3, '/uploads/locations/129_上海欢乐谷.jpg', '上海欢乐谷是大型游乐园，拥有刺激游乐设施和精彩表演，适合全家', '上海市松江区林湖路888号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (130, '佘山国家森林公园', 1, '公园', 58, 3, '/uploads/locations/130_佘山国家森林公园.jpg', '佘山国家森林公园绿意盎然，登高望远，自然与人文交融。', '上海市松江区佘山镇外青松公路 佘山国家森林公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (131, '枫泾古镇', 1, '古建筑', 86, 4, '/uploads/locations/131_枫泾古镇.jpg', '枫泾古镇，江南水乡风情，古桥流水人家，风景如画。', '上海市金山区亭枫公路8588弄28号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (132, '长兴岛郊野公园', 1, '公园', 66, 4, '/uploads/locations/132_长兴岛郊野公园.jpg', '长兴岛郊野公园绿意盎然，休闲娱乐亲近自然好去处。', '上海市崇明区秋柑路666号 长兴岛郊野公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (133, '迪士尼小镇', 1, '旅游景点', 77, 5, '/uploads/locations/133_迪士尼小镇.jpg', '迪士尼乐园配套商业区，购物餐饮娱乐一应俱全。', '上海市浦东新区川沙镇黄赵路310号上海迪士尼度假区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (134, '中国航海博物馆', 1, '文化场所', 22, 5, '/uploads/locations/134_中国航海博物馆.jpg', '中国航海博物馆展示航海历史与科技，寓教于乐。', '上海市浦东新区申港大道197号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (135, '锦江乐园', 1, '游乐园', 23, 3, '/uploads/locations/135_锦江乐园.jpg', '锦江乐园是上海经典游乐园，拥有刺激游乐设施和欢乐氛围。', '西安市武侯区度假路925号 锦江乐园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (136, '上海静安寺', 1, '寺庙', 11, 3, '/uploads/locations/136_上海静安寺.jpg', '静安寺是上海著名古刹，闹市中的佛教圣地，香火鼎盛。', '上海市黄浦区福佑路168号 上海静安寺');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (137, '上海科技馆', 1, '文化场所', 14, 3, '/uploads/locations/137_上海科技馆.jpg', '上海科技馆展示前沿科技，互动体验丰富，适合亲子探索。', '上海市浦东新区川周公路与秀沿路交叉口北200米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (138, '天主教上海教区徐家汇圣依纳爵主教座堂', 1, '文化古迹', 17, 3, '/uploads/locations/138_天主教上海教区徐家汇圣依纳爵主教座堂.jpg', '徐家汇天主堂是上海最大哥特式教堂，建筑宏伟壮观。', '上海市徐汇区浦西路158(徐家汇地铁站8号口步行170米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (139, '上海四行仓库抗战纪念馆', 1, '文物古迹', 99, 3, '/uploads/locations/139_上海四行仓库抗战纪念馆.jpg', '上海四行仓库抗战纪念馆展示珍贵文物古迹，铭记抗战历史。', '上海市静安区光复路21号(曲阜路地铁站2号口步行300米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (140, '人民公园', 1, '公园', 87, 3, '/uploads/locations/140_人民公园.jpg', '人民公园绿树成荫，休闲娱乐好去处。', '上海市西城区人民公园景区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (141, '龙华寺', 1, '寺庙', 67, 4, '/uploads/locations/141_龙华寺.jpg', '龙华寺是上海著名古刹，香火鼎盛，建筑庄严，环境清幽。', '上海市徐汇区龙华路2853号龙华寺(龙华地铁站3号口步行490米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (142, '宋庆龄故居', 1, '文物古迹', 67, 4, '/uploads/locations/142_宋庆龄故居.jpg', '宋庆龄故居展现文物古迹魅力，传承历史文化底蕴。', '上海市徐汇区淮海中路1843号宋庆龄故居内');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (143, '安亭老街', 1, '文物古迹', 45, 2, '/uploads/locations/143_安亭老街.jpg', '安亭老街文物古迹众多，漫步古巷感受历史韵味。', '上海市嘉定区嘉定区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (144, '滨江公园', 1, '公园', 84, 2, '/uploads/locations/144_滨江公园.jpg', '滨江公园绿意盎然，休闲漫步赏江景好去处。', '深圳市南山区滨江公园景区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (145, '上海电影博物馆', 1, '文化场所', 82, 2, '/uploads/locations/145_上海电影博物馆.jpg', '上海电影博物馆展示百年光影艺术，体验电影魅力。', '上海市徐汇区漕溪北路595号A座(上海体育馆地铁站1号口步行450米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (146, '丁香花园', 1, '文物古迹', 81, 2, '/uploads/locations/146_丁香花园.jpg', '丁香花园，百年文物古迹，典雅幽静，赏花怀古胜地。', '北京市丰台区王佐镇南宫南路1号 丁香花园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (147, '西岸美术馆', 1, '文化场所', 17, 3, '/uploads/locations/147_西岸美术馆.jpg', '西岸美术馆坐落黄浦江畔，现代艺术与江景交融，是上海文化新地标', '北京市东城区五四大街1号 西岸美术馆');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (148, '广州塔', 1, '旅游景点', 18, 3, '/uploads/locations/148_广州塔.jpg', '广州地标建筑，登高可俯瞰珠江两岸美景。', '广东省广州市海珠区阅江西路222号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (149, '白云山', 1, '自然景观', 28, 3, '/uploads/locations/149_白云山.jpg', '广州最著名的山岳型风景区，植被丰富，景色优美。', '广东省广州市白云区广园中路801号 白云山');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (150, '广东省博物馆', 1, '文化场所', 37, 3, '/uploads/locations/150_广东省博物馆.jpg', '广东省博物馆展示岭南文化瑰宝，是了解广东历史与艺术的窗口。', '广东省广州市天河区珠江东路2号(大剧院地铁站B口步行180米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (151, '大夫山森林公园', 1, '公园', 45, 1, '/uploads/locations/151_大夫山森林公园.jpg', '大夫山森林公园绿意盎然，骑行徒步亲近自然好去处。', '广东省广州市番禺区禺山西路668号大夫山森林公园内(东南角)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (152, '长隆旅游度假区', 1, '旅游景点', 36, 3, '/uploads/locations/152_长隆旅游度假区.jpg', '长隆旅游度假区是集主题乐园、动物世界和水上乐园于一体的综合旅', '广东省广州市番禺区兴边街与海堤路交叉口西南180米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (153, '余荫山房', 1, '文物古迹', 77, 3, '/uploads/locations/153_余荫山房.jpg', '岭南园林瑰宝，清代文物古迹，精巧雅致，文化底蕴深厚。', '广东省广州市番禺区南村北大街');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (154, '广州圣心大教堂', 1, '文化古迹', 61, 4, '/uploads/locations/154_广州圣心大教堂.jpg', '广州圣心大教堂，哥特式建筑瑰宝，中西文化交融的见证。', '广东省广州市越秀区一德路56号 广州圣心大教堂');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (155, '长隆欢乐世界', 1, '游乐园', 62, 1, '/uploads/locations/155_长隆欢乐世界.jpg', '长隆欢乐世界是刺激与欢乐并存的游乐园。', '广东省广州市番禺区汉溪大道666号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (156, '中山纪念堂', 1, '文物古迹', 57, 3, '/uploads/locations/156_中山纪念堂.jpg', '中山纪念堂是广州著名文物古迹，庄严肃穆，展现革命历史风貌。', '广东省广州市越秀区东风中路299号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (157, '光孝寺', 1, '寺庙', 75, 3, '/uploads/locations/157_光孝寺.jpg', '光孝寺是岭南古刹，香火鼎盛，环境清幽，历史底蕴深厚。', '广东省广州市越秀区光孝路109号光孝寺(西门口地铁站C口步行440米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (158, '广州博物馆', 1, '文化场所', 29, 3, '/uploads/locations/158_广州博物馆.jpg', '广州博物馆展示岭南文化瑰宝，历史艺术荟萃之地。', '广东省广州市天河区珠江东路2号(大剧院地铁站B口步行180米) 广州博物馆');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (159, '大佛古寺', 1, '寺庙', 47, 3, '/uploads/locations/159_大佛古寺.jpg', '千年古寺大佛庄严，禅意悠远静心圣地。', '广东省广州市越秀区北京路文化旅游区(公园前地铁站出入口步行440米) 大佛古寺');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (160, '中心湖公园', 1, '公园', 29, 3, '/uploads/locations/160_中心湖公园.jpg', '中心湖公园绿树成荫湖光秀美，休闲散步赏景好去处。', '北京市顺义区石园南大街10号仁和公园 中心湖公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (161, '深圳欢乐谷', 1, '游乐园', 23, 3, '/uploads/locations/161_深圳欢乐谷.jpg', '深圳欢乐谷是充满刺激与欢乐的主题游乐园，适合全家游玩。', '广东省深圳市南山区侨城西街18号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (162, '都江堰景区', 1, '文化古迹', 46, 3, '/uploads/locations/162_都江堰景区.jpg', '都江堰风景区，千年水利奇观，自然人文交融。', '四川省成都市都江堰市离堆公园路都江堰景区内(南侧)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (163, '成都大熊猫繁育研究基地', 1, '旅游景点', 64, 3, '/uploads/locations/163_成都大熊猫繁育研究基地.jpg', '全球熊猫保护研究中心，可近距离观赏国宝熊猫。', '四川省成都市成华区熊猫大道1375号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (164, '成都动物园', 1, '动物园', 38, 3, '/uploads/locations/164_成都动物园.jpg', '成都动物园动物种类丰富，适合亲子游玩亲近自然。', '四川省成都市成华区昭觉寺南路234号(动物园地铁站A口步行460米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (165, '文殊院', 1, '寺庙', 83, 1, '/uploads/locations/165_文殊院.jpg', '文殊院是成都著名古寺，香火鼎盛，环境清幽，禅意浓厚。', '重庆市朝阳区观光路218号 文殊院');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (166, '青城山', 1, '文化古迹', 46, 4, '/uploads/locations/166_青城山.jpg', '青城山风景区，道教发源地，幽静秀美，避暑胜地。', '四川省成都市都江堰市青城山镇青城村2组青城山');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (167, '白鹭湾湿地公园', 1, '公园', 44, 4, '/uploads/locations/167_白鹭湾湿地公园.jpg', '白鹭湾湿地公园生态优美，是观鸟休闲的绝佳去处。', '四川省成都市锦江区湿地路');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (168, '音乐百花谷', 1, '旅游景点', 47, 4, '/uploads/locations/168_音乐百花谷.jpg', '音乐百花谷，四季花海与美妙旋律交织的浪漫旅游景点。', '四川省成都市新都区叠秀路1777号音乐百花谷内');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (169, '四川博物院', 1, '文化场所', 58, 4, '/uploads/locations/169_四川博物院.jpg', '四川博物院展示巴蜀文化瑰宝，藏品丰富，历史深厚。', '四川省成都市青羊区小河街1号 四川博物院');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (170, '老君山', 1, '文化古迹', 15, 4, '/uploads/locations/170_老君山.jpg', '道教圣地老君山，云海奇峰，仙境风光令人神往。', '河南省洛阳市栾川县七里坪村21组 老君山');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (171, '四川博物院', 1, '文化场所', 93, 3, '/uploads/locations/171_四川博物院.jpg', '四川博物院展示巴蜀文化瑰宝，藏品丰富，历史深厚。', '四川省成都市青羊区小河街1号 四川博物院');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (172, '成都武侯祠博物馆', 1, '文化场所', 56, 3, '/uploads/locations/172_成都武侯祠博物馆.jpg', '成都武侯祠博物馆，三国文化胜地，古建园林相映成趣。', '四川省成都市武侯区武侯祠大街231号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (173, '成都欢乐谷', 1, '游乐园', 75, 0, '/uploads/locations/173_成都欢乐谷.jpg', '成都欢乐谷是充满刺激与欢乐的游乐园，适合全家畅玩。', '四川省成都市金牛区西华大道16号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (174, '熊猫谷', 1, '动物园', 37, 1, '/uploads/locations/174_熊猫谷.jpg', '熊猫谷是亲近国宝的动物园，可观赏大熊猫自然栖息状态。', '重庆市南山区旅游路960号 熊猫谷');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (175, '清水河公园', 1, '公园', 83, 2, '/uploads/locations/175_清水河公园.jpg', '清水河公园绿树成荫，环境优美，适合休闲散步。', '四川省成都市武侯区清溪路与清水长道交叉口西40米 清水河公园');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (176, '国色天乡陆地乐园', 1, '游乐园', 24, 2, '/uploads/locations/176_国色天乡陆地乐园.jpg', '国色天乡陆地乐园，欢乐刺激的游乐园体验。', '四川省成都市温江区万春镇天乡路二段88号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (177, '天津古文化街旅游区', 1, '旅游景点', 35, 2, '/uploads/locations/177_天津古文化街旅游区.jpg', '天津古文化街旅游区，古韵浓厚，特色商铺林立，展现津门风情。', '天津市南开区通北路');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (178, '天津之眼摩天轮', 1, '旅游景点', 26, 3, '/uploads/locations/178_天津之眼摩天轮.jpg', '天津之眼摩天轮，俯瞰海河夜景，浪漫地标之选。', '天津市红桥区子牙河南路与三条石大街交叉口东北20米 天津之眼摩天轮');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (179, '黄崖关长城风景区', 1, '文物古迹', 53, 4, '/uploads/locations/179_黄崖关长城风景区.jpg', '黄崖关长城雄伟险峻，保存完好的明代军事防御体系，珍贵文物古迹', '天津市蓟州区卫围公路黄崖关长城风景区八卦城入口处');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (180, '天津方特欢乐世界', 1, '游乐园', 14, 4, '/uploads/locations/180_天津方特欢乐世界.jpg', '天津方特欢乐世界，刺激游乐项目与梦幻主题体验的欢乐天堂。', '天津市滨海新区中生大道4888号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (181, '南京博物院', 1, '文化场所', 37, 4, '/uploads/locations/181_南京博物院.jpg', '南京博物院珍藏丰富，展现中华千年文化瑰宝。', '江苏省南京市玄武区中山东路321号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (182, '老门东', 1, '旅游景点', 48, 2, '/uploads/locations/182_老门东.jpg', '老门东古韵悠长，青砖黛瓦间尽显金陵风情。', '江苏省南京市秦淮区夫子庙街道剪子巷54号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (183, '玄武湖公园', 1, '公园', 30, 3, '/uploads/locations/183_玄武湖公园.jpg', '玄武湖公园风景秀丽，湖光山色相映成趣，是休闲放松的理想之地。', '江苏省南京市玄武区玄武巷1号玄武湖公园内(西侧)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (184, '夫子庙', 1, '旅游景点', 24, 4, '/uploads/locations/184_夫子庙.jpg', '南京夫子庙，千年文化圣地，美食购物天堂，秦淮风光醉游人。', '江苏省南京市秦淮区平江府路80-1(夫子庙地铁站2号口步行170米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (185, '明孝陵景区', 1, '文化古迹', 36, 2, '/uploads/locations/185_明孝陵景区.jpg', '明孝陵景区，世界文化遗产，古朴庄严，风景如画。', '江苏省南京市玄武区紫金山路5号 明孝陵景区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (186, '南京城墙', 1, '文物古迹', 27, 4, '/uploads/locations/186_南京城墙.jpg', '南京城墙，明代文物古迹，现存最长都城垣，登临俯瞰金陵胜景。', '江苏省南京市秦淮区中华路中华门-南京城墙');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (187, '明故宫', 1, '文物古迹', 18, 3, '/uploads/locations/187_明故宫.jpg', '明故宫遗址展示明代皇家建筑遗迹，珍贵文物古迹见证历史辉煌。', '江苏省南京市玄武区中山东路311-3号南京明故宫遗址公园内(南侧)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (188, '西湖风景区', 1, '旅游景点', 81, 2, '/uploads/locations/188_西湖风景区.jpg', '杭州著名景点，湖光山色，十景闻名，美不胜收。', '浙江省杭州市西湖区龙井路1号 西湖风景区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (189, '杭州动物园', 1, '动物园', 36, 1, '/uploads/locations/189_杭州动物园.jpg', '杭州动物园汇聚珍稀动物，亲子游玩胜地，亲近自然乐趣无穷。', '浙江省杭州市西湖区虎跑路40号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (190, '塘栖古镇景区', 1, '古建筑', 73, 4, '/uploads/locations/190_塘栖古镇景区.jpg', '塘栖古镇景区，江南水乡风情，古韵悠长，风景如画。', '浙江省杭州市临平区广济路与致和堂街交叉口西北80米 塘栖古镇景区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (191, '湖北省博物馆', 1, '文化场所', 91, 2, '/uploads/locations/191_湖北省博物馆.jpg', '湖北省博物馆展示荆楚文化瑰宝，珍品荟萃，历史深厚。', '湖北省武汉市武昌区东湖路160号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (192, '黄鹤楼', 1, '文物古迹', 86, 4, '/uploads/locations/192_黄鹤楼.jpg', '武汉地标建筑，俯瞰长江，诗情画意。', '湖北省武汉市武昌区蛇山西山坡特1号(地铁司门口黄鹤楼站A出口步行500m)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (193, '洪崖洞民俗风貌区', 1, '自然景观', 97, 3, '/uploads/locations/193_洪崖洞民俗风貌区.jpg', '重庆特色景点，吊脚楼建筑群，夜景璀璨。', '重庆市渝中区嘉陵江滨江路88号(小什字地铁站9号口步行430米)');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (194, '重庆欢乐谷', 1, '游乐园', 25, 3, '/uploads/locations/194_重庆欢乐谷.jpg', '重庆欢乐谷是充满刺激与欢乐的游乐园，适合全家畅玩。', '重庆市渝北区重庆市礼嘉街道礼嘉街道金渝大道29号重庆欢乐谷内');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (195, '福建土楼(南靖)云水谣景区', 1, '文化古迹', 37, 5, '/uploads/locations/195_福建土楼(南靖)云水谣景区.jpg', '南靖云水谣，土楼奇观与山水相映，古朴风情令人流连忘返。', '福建省漳州市南靖县官洋村');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (196, '云洞岩', 1, '自然景观', 48, 4, '/uploads/locations/196_云洞岩.jpg', '云洞岩风景区奇石嶙峋，洞穴幽深，自然景观独特迷人。', '福建省漳州市龙文区云洞岩风景区山门南140米');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (197, '福建土楼(南靖)景区', 1, '文物古迹', 50, 4, '/uploads/locations/197_福建土楼(南靖)景区.jpg', '福建土楼(南靖)景区，世界文化遗产，独特圆形民居展现客家智慧', '福建省漳州市南靖县书洋上坂村田寮坑');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (198, '南普陀寺', 1, '寺庙', 40, 3, '/uploads/locations/198_南普陀寺.jpg', '南普陀寺是厦门著名古刹，香火鼎盛，风景秀丽。', '福建省厦门市思明区思明南路515号');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (199, '鼓浪屿', 1, '旅游景点', 98, 3, '/uploads/locations/199_鼓浪屿.jpg', '厦门著名景点，欧式建筑，钢琴之岛，文艺气息浓厚。', '福建省厦门市思明区晃岩路35-6号 鼓浪屿');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (200, '太姥山景区', 1, '自然景观', 46, 4, '/uploads/locations/200_太姥山景区.jpg', '太姥山风景区奇峰怪石云海缭绕，自然奇观令人流连忘返。', '福建省宁德市福鼎市太姥山风景名胜区内 太姥山景区');
INSERT INTO `locations` (`location_id`, `name`, `type`, `keyword`, `popularity`, `evaluation`, `image_url`, `description`, `address`) VALUES (201, '福山森林公园', 1, '公园', 99, 5, '/uploads/locations/201_福山森林公园.jpg', '福山森林公园绿意盎然，空气清新，是休闲放松的理想去处。', '福建省南平市邵武市熙春东路156号');
COMMIT;

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users` (
  `user_id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) DEFAULT NULL,
  `avatar` varchar(255) DEFAULT 'default_avatar.jpg',
  PRIMARY KEY (`user_id`),
  UNIQUE KEY `email_UNIQUE` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of users
-- ----------------------------
BEGIN;
INSERT INTO `users` (`user_id`, `username`, `email`, `password`, `avatar`) VALUES (1, 'admin', 'admin@example.com', '123456', 'default_avatar.jpg');
COMMIT;

-- ----------------------------
-- Table structure for article_favorites
-- ----------------------------
DROP TABLE IF EXISTS `article_favorites`;
CREATE TABLE `article_favorites` (
  `user_id` int NOT NULL,
  `article_id` int NOT NULL,
  `created_at` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`user_id`,`article_id`),
  KEY `article_id` (`article_id`),
  CONSTRAINT `article_favorites_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `article_favorites_ibfk_2` FOREIGN KEY (`article_id`) REFERENCES `articles` (`article_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of article_favorites
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for vertexes
-- ----------------------------
DROP TABLE IF EXISTS `vertexes`;
CREATE TABLE `vertexes` (
  `vertex_id` int NOT NULL,
  `label` varchar(255) DEFAULT NULL,
  `x` int NOT NULL,
  `y` int NOT NULL,
  `type` int NOT NULL,
  `f6` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`vertex_id`) USING BTREE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of vertexes
-- ----------------------------
BEGIN;
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (0, 15, 330, '西门', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (1, 15, 660, '青年公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (2, 15, 535, '学十三公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (3, 150, 730, '学十一公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (4, 200, 690, '学九公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (5, 100, 660, '留学生公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (6, 60, 600, '学五公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (7, 60, 540, '学三公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (8, 60, 450, '学一公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (9, 170, 710, '学十公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (10, 180, 625, '学八公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (11, 180, 550, '学四公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (12, 180, 420, '学二公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (13, 180, 700, '经管楼', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (14, 300, 700, '学六公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (15, 450, 700, '青年教师公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (16, 470, 460, '学29公寓', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (17, 100, 400, '教四楼', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (18, 200, 400, '教一楼', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (19, 245, 330, '主楼', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (20, 100, 300, '教三楼', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (21, 250, 300, '教二楼', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (22, 180, 650, '综合食堂东门', 2, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (23, 310, 610, '学苑风味餐厅（东门路口）', 2, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (24, 310, 570, '学生食堂（西南路口）', 2, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (25, 200, 630, '麦当劳', 2, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (26, 180, 180, '校医院（南门外第一个路口）', 2, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (27, 210, 520, '图书馆', 3, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (28, 320, 280, '科学会堂南门', 3, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (29, 250, 630, '综合服务楼', 3, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (30, 110, 640, '综合食堂西门', 3, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (31, 100, 690, '教九', 3, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (32, 310, 510, '篮球场', 4, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (33, 430, 380, '体育馆', 4, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (34, 480, 440, '游泳馆', 4, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (35, 420, 380, '体育场', 4, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (36, 15, 750, '北邮锦江酒店', 4, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (37, 190, 740, '北门快递站', 5, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (38, 180, 220, '中门邮局', 5, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (39, 15, 420, '邮局', 5, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (40, 440, 490, '东配楼', 5, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (41, 150, 750, '北门外卖柜', 6, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (42, 15, 350, '西门外卖柜', 6, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (43, 320, 750, '学六外卖柜', 6, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (44, 500, 480, '东门外卖柜', 6, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (45, 170, 220, '中门外卖柜', 6, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (46, 30, 57, '学十三洗衣房', 7, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (47, 270, 730, '学六洗衣房', 7, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (48, 70, 540, '学三洗衣房', 7, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (49, 140, 540, '学四洗衣房', 7, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (50, 140, 500, '学二洗衣房', 7, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (51, 240, 620, '物美超市', 8, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (52, 255, 620, '瑞幸咖啡', 8, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (53, 270, 620, '打印店', 8, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (54, 60, 220, '校车车库', 8, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (55, 150, 570, 'ATM', 8, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (56, 180, 680, '学生活动中心（路口）', 9, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (57, 220, 570, '学生发展中心', 9, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (58, 220, 450, '行政办公楼', 9, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (59, 250, 450, '鸿通楼', 9, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (60, 340, 380, '科学会堂北门', 9, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (61, 260, 570, '档案馆', 10, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (62, 260, 690, '大创中心', 10, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (63, 330, 220, '创新楼', 10, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (64, 330, 380, '停车坪', 10, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (65, 340, 690, '科研楼', 10, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (66, 333, 340, '大电视', 11, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (67, 230, 620, '浴室', 11, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (68, 210, 560, '小松林', 11, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (69, 210, 480, '时光广场', 11, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (70, 150, 350, '主席像', 11, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (71, 330, 280, '李白烈士雕像', 11, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (72, 175, 760, '北门', 1, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (73, 175, 690, '经管院左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (74, 175, 680, '学十公寓右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (75, 175, 640, '综合食堂右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (76, 175, 580, '学八公寓右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (77, 175, 570, '小松林左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (78, 175, 550, '学四公寓右上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (79, 175, 520, '图书馆左边', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (80, 175, 460, '教四楼右上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (81, 175, 400, '教四楼右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (82, 175, 285, '教三楼右上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (83, 175, 220, '教三楼右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (84, 100, 740, '学十公寓左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (85, 100, 700, '学十一公寓右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (86, 100, 670, '教九右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (87, 100, 660, '学八公寓左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (88, 100, 587, '学八公寓左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (89, 100, 547, '学四公寓左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (90, 100, 500, '学二公寓左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (91, 30, 610, '学五公寓左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (92, 30, 400, '教四楼左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (93, 310, 690, '科研楼左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (94, 310, 685, '学六公寓右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (95, 310, 633, '锅炉房右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (96, 310, 530, '学生食堂左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (97, 310, 460, '篮球场左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (98, 310, 420, '停车场左边', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (99, 310, 395, '教一楼右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (100, 310, 300, '主楼右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (101, 310, 225, '教二楼右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (102, 350, 380, '科学会堂右上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (103, 350, 290, '创新楼右上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (104, 350, 225, '创新楼右下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (105, 386, 356, '学生发展中心左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (106, 450, 520, '学29公寓左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (107, 450, 450, '学29公寓左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (108, 30, 450, '教四楼左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (109, 180, 340, '主席像右边', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (110, 30, 330, '进入西门后的路口', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (111, 30, 190, '教三左上角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (112, 30, 230, '教三左下角', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (113, 180, 750, '进入北门后路路口', 0, NULL);
INSERT INTO `vertexes` (`vertex_id`, `x`, `y`, `label`, `type`, `f6`) VALUES (114, 350, 420, '体育馆外路口', 0, NULL);
COMMIT;

-- ----------------------------
-- Table structure for location_browse_history
-- ----------------------------
DROP TABLE IF EXISTS `location_browse_history`;
CREATE TABLE `location_browse_history` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `location_id` int NOT NULL,
  `browse_time` datetime DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `location_id` (`location_id`),
  CONSTRAINT `location_browse_history_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`),
  CONSTRAINT `location_browse_history_ibfk_2` FOREIGN KEY (`location_id`) REFERENCES `locations` (`location_id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of location_browse_history
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for location_favorites
-- ----------------------------
DROP TABLE IF EXISTS `location_favorites`;
CREATE TABLE `location_favorites` (
  `user_id` INT NOT NULL,
  `location_id` INT NOT NULL,
  `created_at` TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (user_id, location_id),
  FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE,
  FOREIGN KEY (location_id) REFERENCES locations(location_id) ON DELETE CASCADE
);

-- 创建索引以提高查询性能
CREATE INDEX idx_location_favorites_user_id ON location_favorites(user_id);
CREATE INDEX idx_location_favorites_location_id ON location_favorites(location_id);

-- ----------------------------
-- Records of location_favorites
-- ----------------------------
BEGIN;
COMMIT;

SET FOREIGN_KEY_CHECKS = 1;
-- ----------------------------
-- Table structure for restaurant
-- ----------------------------
DROP TABLE IF EXISTS `restaurant`;
CREATE TABLE `restaurant` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) DEFAULT NULL,
  `cuisine_type` varchar(255) DEFAULT NULL,
  `popularity` int(11) DEFAULT NULL,
  `evaluation` float DEFAULT NULL,
  `number_of_view` int(11) DEFAULT NULL,
  `dishes_name(price)` varchar(255) DEFAULT NULL,
  `dishes_name1(price)` varchar(255) DEFAULT NULL,
  `dishes_name2(price)` varchar(255) DEFAULT NULL,
  `dishes_image` varchar(255) DEFAULT NULL,
  `dishes_image1` varchar(255) DEFAULT NULL,
  `dishes_image2` varchar(255) DEFAULT NULL,
  `average_price_perperson` float DEFAULT NULL,
  `x` int(11) DEFAULT NULL,
  `y` int(11) DEFAULT NULL,
  `image_url` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=61 DEFAULT CHARSET=utf8mb4;

-- ----------------------------
-- Records of restaurant
-- ----------------------------
BEGIN;
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (1, '新和小馆', '北京菜', 2967, 4.3, 9622, '烤鸭（158）', '金汤酸菜鱼（88）', '京酱肉丝（42）', '/uploads/dishes/烤鸭.jpg', '/uploads/dishes/金汤酸菜鱼.jpg', '/uploads/dishes/京酱肉丝.jpg', 65, 500, 950, '/uploads/restaurants/新和小馆.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (2, '布拉格餐厅', '西餐', 1872, 4.3, 13196, '布拉格精选混合肉盘（188）', '意大利肉酱面（49）', '欧式黑松露奶油蘑菇浓汤（49）', '/uploads/dishes/布拉格精选混合肉盘.jpg', '/uploads/dishes/意大利肉酱面.jpg', '/uploads/dishes/欧式黑松露奶油蘑菇浓汤.jpg', 143, 30, 700, '/uploads/restaurants/布拉格餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (3, '玉林烤鸭店', '广西菜', 4510, 4.4, 13528, '王牌烤鸭（188)', '贝勒爷烤羊肉（88）', '广西特色干烧鱼（138）', '/uploads/dishes/王牌烤鸭.jpg', '/uploads/dishes/贝勒爷烤羊肉.jpg', '/uploads/dishes/广西特色干烧鱼.jpg', 96, 420, -430, '/uploads/restaurants/玉林烤鸭店.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (4, '牛排家', '西餐', 8078, 4.8, 17858, '经典极佳级牛小排（298）', '精品惠灵顿（698）', '果木炙烤极佳级牛小排（278）', '/uploads/dishes/经典极佳级牛小排.jpg', '/uploads/dishes/精品惠灵顿.jpg', '/uploads/dishes/果木炙烤极佳级牛小排.jpg', 238, 130, -640, '/uploads/restaurants/牛排家.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (5, '悦融琥珀', '京鲁菜', 2247, 4.8, 11186, '大匠葱烧鱼头（398）', '悦融酥香嫩烤鸭（288）', '致味葱烧海参（188）', '/uploads/dishes/大匠葱烧鱼头.jpg', '/uploads/dishes/悦融酥香嫩烤鸭.jpg', '/uploads/dishes/致味葱烧海参.jpg', 165, 1340, 1160, '/uploads/restaurants/悦融琥珀.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (6, '庆和楼', '北京菜', 7660, 4.6, 16450, '贝勒爷烤肉（98）', '京城小酥肉（96）', '松鼠桂鱼（128）', '/uploads/dishes/贝勒爷烤肉.jpg', '/uploads/dishes/京城小酥肉.jpg', '/uploads/dishes/松鼠桂鱼.jpg', 126, 1540, 40, '/uploads/restaurants/庆和楼.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (7, '聚宝源', '北京菜', 13804, 4.4, 59000, '手切鲜羊肉（46）', '手切鲜羊上脑（52）', '鲜牛百叶（48）', '/uploads/dishes/手切鲜羊肉.jpg', '/uploads/dishes/手切鲜羊上脑.jpg', '/uploads/dishes/鲜牛百叶.jpg', 120, 2110, 1520, '/uploads/restaurants/聚宝源.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (8, '佳木斯人在北京', '东北菜', 14337, 4.4, 39102, '佳木斯特色拌菜（35）', '羊肉串（27.7）', '特色大冷面（19.8）', '/uploads/dishes/佳木斯特色拌菜.jpg', '/uploads/dishes/羊肉串.jpg', '/uploads/dishes/特色大冷面.jpg', 77, 2110, 3000, '/uploads/restaurants/佳木斯人在北京.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (9, '广州顺德菜馆', '粤菜', 1173, 3.9, 1901, '三杯鸡（58）', '港式烧鹅（78）', '顺德特色桑拿鸡（128）', '/uploads/dishes/三杯鸡.jpg', '/uploads/dishes/港式烧鹅.jpg', '/uploads/dishes/顺德特色桑拿鸡.jpg', 75, 1200, 2000, '/uploads/restaurants/广州顺德菜馆.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (10, '居桢会缘海鲜酒楼', '潮州菜', 2607, 4.5, 5620, '极品毛血旺（189）', '小炒黄牛肉（68）', '大汉奖牛肉（89）', '/uploads/dishes/极品毛血旺.jpg', '/uploads/dishes/小炒黄牛肉.jpg', '/uploads/dishes/大汉奖牛肉.jpg', 97, 2400, 6400, '/uploads/restaurants/居桢会缘海鲜酒楼.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (11, '徽京小镇', '徽菜', 1196, 4.7, 2612, '徽州臭鳜鱼（188）', '水芹炒肉丝（68）', '红门山羊肉（168）', '/uploads/dishes/徽州臭鳜鱼.jpg', '/uploads/dishes/水芹炒肉丝.jpg', '/uploads/dishes/红门山羊肉.jpg', 133, 448, 915, '/uploads/restaurants/徽京小镇.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (12, '锦府酒楼', '粤菜', 320, 4.5, 791, '鲜笋煮腊排（88）', '春笋炒腊肉（88）', '香椿拌马蹄（78）', '/uploads/dishes/鲜笋煮腊排.jpg', '/uploads/dishes/春笋炒腊肉.jpg', '/uploads/dishes/香椿拌马蹄.jpg', 112, 60, 700, '/uploads/restaurants/锦府酒楼.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (13, '柿子树烤羊腿', '新疆菜', 4652, 4.4, 23318, '招牌烤羊腿（296）', '秘制烤羊排（185）', '烤大虾（10）', '/uploads/dishes/招牌烤羊腿.jpg', '/uploads/dishes/秘制烤羊排.jpg', '/uploads/dishes/烤大虾.jpg', 100, 10, -128, '/uploads/restaurants/柿子树烤羊腿.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (14, '北影主题餐厅', '江西菜', 2791, 4.5, 5505, '江西老表鸭（188', '招牌三杯鸡（188）', '小炒黄牛肉（78）', '/uploads/dishes/江西老表鸭.jpg', '/uploads/dishes/招牌三杯鸡.jpg', '/uploads/dishes/小炒黄牛肉.jpg', 88, 50, 1600, '/uploads/restaurants/北影主题餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (15, '清真祥和斋餐厅', '新疆菜', 250, 3.9, 3277, '大盘鸡（49.9）', '铜锅涮肉（30）', '手扒羊肉（58）', '/uploads/dishes/大盘鸡.jpg', '/uploads/dishes/铜锅涮肉.jpg', '/uploads/dishes/手扒羊肉.jpg', 69, -100, 1300, '/uploads/restaurants/清真祥和斋餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (16, '沸炉重庆老火锅', '重庆菜', 12362, 4.5, 29658, '金牌毛肚（50）', '招牌鸭血（22）', '精选肥牛（39）', '/uploads/dishes/金牌毛肚.jpg', '/uploads/dishes/招牌鸭血.jpg', '/uploads/dishes/精选肥牛.jpg', 95, 1000, 2000, '/uploads/restaurants/沸炉重庆老火锅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (17, '味象餐厅', '北京菜', 85, 3.6, 151, '咖喱牛肉（35）', '私房牛肉面（26）', '麻辣豆腐（22）', '/uploads/dishes/咖喱牛肉.jpg', '/uploads/dishes/私房牛肉面.jpg', '/uploads/dishes/麻辣豆腐.jpg', 28, 350, 830, '/uploads/restaurants/味象餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (18, '郭郭的小院', '东北菜', 2350, 4.3, 7428, '铁锅炖鱼（158）', '铁锅炖大鹅（288）', '东北锅包肉（68）', '/uploads/dishes/铁锅炖鱼.jpg', '/uploads/dishes/铁锅炖大鹅.jpg', '/uploads/dishes/东北锅包肉.jpg', 89, 275, -230, '/uploads/restaurants/郭郭的小院.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (19, '楼上楼茶餐厅', '粤菜', 2641, 4.2, 5888, '北邮凉面（9）', '杏鲍菇三杯鸡（33）', '面包心语（26）', '/uploads/dishes/北邮凉面.jpg', '/uploads/dishes/杏鲍菇三杯鸡.jpg', '/uploads/dishes/面包心语.jpg', 51, 200, 600, '/uploads/restaurants/楼上楼茶餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (20, '同心园饭庄', '北京菜', 12017, 4.3, 38382, '松鼠桂鱼（168）', '八大碗之炖牛肉（88）', '酱羊头肉（58)', '/uploads/dishes/松鼠桂鱼.jpg', '/uploads/dishes/八大碗之炖牛肉.jpg', '/uploads/dishes/酱羊头肉.jpg', 152, 1300, 200, '/uploads/restaurants/同心园饭庄.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (21, '许家菜', '川菜', 4315, 4.6, 11721, '许家飘香牛水煮（156）', '宫保牡丹大虾球（98）', '毛血旺（298）', '/uploads/dishes/许家飘香牛水煮.jpg', '/uploads/dishes/宫保牡丹大虾球.jpg', '/uploads/dishes/毛血旺.jpg', 200, 6000, 4000, '/uploads/restaurants/许家菜.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (22, '巴依老爷新疆美食', '新疆菜', 10429, 4.4, 10236, '馕坑黄金烤肉（136）', '大盘鸡（69）', '老爷家的抓饭（35）', '/uploads/dishes/馕坑黄金烤肉.jpg', '/uploads/dishes/大盘鸡.jpg', '/uploads/dishes/老爷家的抓饭.jpg', 79, 730, 0, '/uploads/restaurants/巴依老爷新疆美食.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (23, '辉哥火锅', '粤菜', 2789, 4.8, 20637, '海鲜拼盘（228）', '招牌黄金花椒鸡汤（398）', '招牌雪花牛肉（389）', '/uploads/dishes/海鲜拼盘.jpg', '/uploads/dishes/招牌黄金花椒鸡汤.jpg', '/uploads/dishes/招牌雪花牛肉.jpg', 350, 0, -4400, '/uploads/restaurants/辉哥火锅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (24, '第六季自助餐厅', '自助餐', 39464, 4.4, 104551, '单人午餐卷（289）', '单人晚餐卷（309）', '快乐星期一单人午餐（309）', '/uploads/dishes/单人午餐卷.jpg', '/uploads/dishes/单人晚餐卷.jpg', '/uploads/dishes/快乐星期一单人午餐.jpg', 349, 1100, 1600, '/uploads/restaurants/第六季自助餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (25, '疆来', '新疆菜', 2515, 4.4, 4567, '面包羊腿（189）', '新疆大盘鸡（98）', '八毛凉皮（32）', '/uploads/dishes/面包羊腿.jpg', '/uploads/dishes/新疆大盘鸡.jpg', '/uploads/dishes/八毛凉皮.jpg', 88, -400, 1000, '/uploads/restaurants/疆来.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (26, '杨记老门框百年卤煮', '北京菜', 326, 3.9, 623, '老北京爆肚（48）', '老北京炸酱面（25）', '精品卤煮（45）', '/uploads/dishes/老北京爆肚.jpg', '/uploads/dishes/老北京炸酱面.jpg', '/uploads/dishes/精品卤煮.jpg', 40, 410, 0, '/uploads/restaurants/杨记老门框百年卤煮.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (27, '利桥顺酒楼', '北京菜', 6432, 4.3, 45431, '招牌驴紫盖（258）', '抓炒鲈鱼（158）', '全丝驴胶（58）', '/uploads/dishes/招牌驴紫盖.jpg', '/uploads/dishes/抓炒鲈鱼.jpg', '/uploads/dishes/全丝驴胶.jpg', 85, -860, 440, '/uploads/restaurants/利桥顺酒楼.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (28, '朴秀英韩国传统烤肉', '韩国菜', 17999, 4.4, 95529, '厚切排酸黑猪五花肉（68）', '雪花牛肋条（98）', '冠军冷面（28）', '/uploads/dishes/厚切排酸黑猪五花肉.jpg', '/uploads/dishes/雪花牛肋条.jpg', '/uploads/dishes/冠军冷面.jpg', 130, 1000, 2000, '/uploads/restaurants/朴秀英韩国传统烤肉.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (29, '山河屯铁锅炖', '东北菜', 6896, 4.4, 26269, '铁锅炖大鹅（298）', '排骨锅（258）', '花卷（19）', '/uploads/dishes/铁锅炖大鹅.jpg', '/uploads/dishes/排骨锅.jpg', '/uploads/dishes/花卷.jpg', 93, 450, 950, '/uploads/restaurants/山河屯铁锅炖.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (30, '嘿！延边炭火烤肉', '东北菜', 3376, 4.8, 19150, '延杰冷面（21.8）', '咱家肥牛肉（39.8）', '咱家瘦牛肉（42.8）', '/uploads/dishes/延杰冷面.jpg', '/uploads/dishes/咱家肥牛肉.jpg', '/uploads/dishes/咱家瘦牛肉.jpg', 90, 340, 0, '/uploads/restaurants/嘿！延边炭火烤肉.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (31, '祁小小的小面', '西北菜', 651, 4.1, 469, '招牌牛肉面（29.9）', '豌杂面（22）', '招牌重庆小面（18）', '/uploads/dishes/招牌牛肉面.jpg', '/uploads/dishes/豌杂面.jpg', '/uploads/dishes/招牌重庆小面.jpg', 23, 450, 950, '/uploads/restaurants/祁小小的小面.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (32, '晋来顺手擀面', '山西菜', 186, 3.7, 297, '特色三合一拌面（26）', '扁豆肉丝拌面（26）', '茄子肉丝拌面（22）', '/uploads/dishes/特色三合一拌面.jpg', '/uploads/dishes/扁豆肉丝拌面.jpg', '/uploads/dishes/茄子肉丝拌面.jpg', 27, 100, -400, '/uploads/restaurants/晋来顺手擀面.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (33, '龚二姐湖南粉面馆', '湖南菜', 4285, 4.1, 48779, '头牌牛肉雪里红（35）', '长沙原汤肉丝（24）', '特色麻辣牛肉面（29）', '/uploads/dishes/头牌牛肉雪里红.jpg', '/uploads/dishes/长沙原汤肉丝.jpg', '/uploads/dishes/特色麻辣牛肉面.jpg', 39, 700, 2400, '/uploads/restaurants/龚二姐湖南粉面馆.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (34, '黔粉堂', '贵州菜', 1651, 4.2, 3645, '贵州牛肉粉（34）', '贵州羊肉粉（29）', '招牌贵州带皮羊肉粉（34）', '/uploads/dishes/贵州牛肉粉.jpg', '/uploads/dishes/贵州羊肉粉.jpg', '/uploads/dishes/招牌贵州带皮羊肉粉.jpg', 31, 450, 950, '/uploads/restaurants/黔粉堂.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (35, '姥姥家春饼店', '北京菜', 7825, 4.2, 32551, '秘制肘子（46）', '炒合菜（32）', '香辣肉丝（39）', '/uploads/dishes/秘制肘子.jpg', '/uploads/dishes/炒合菜.jpg', '/uploads/dishes/香辣肉丝.jpg', 63, -250, -950, '/uploads/restaurants/姥姥家春饼店.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (36, '金谷园饺子馆', '北京菜', 14702, 4.1, 133917, '葱麻鸡（15）', '鲅鱼饺子（15）', '青瓜鲜虾饺子（18）', '/uploads/dishes/葱麻鸡.jpg', '/uploads/dishes/鲅鱼饺子.jpg', '/uploads/dishes/青瓜鲜虾饺子.jpg', 52, 500, 950, '/uploads/restaurants/金谷园饺子馆.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (37, '潇湘阁', '湖南菜', 2807, 4.5, 12946, '金钱蛋（39)', '小炒黄牛肉（49）', '肉末茄子煲（35）', '/uploads/dishes/金钱蛋.jpg', '/uploads/dishes/小炒黄牛肉.jpg', '/uploads/dishes/肉末茄子煲.jpg', 79, -3000, 2000, '/uploads/restaurants/潇湘阁.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (38, '竹叶刷肉店', '北京菜', 2129, 4.7, 11279, '炭烧羊肉串（6）', '手切鲜羊后腿（57）', '手切极品鲜羊肉（59）', '/uploads/dishes/炭烧羊肉串.jpg', '/uploads/dishes/手切鲜羊后腿.jpg', '/uploads/dishes/手切极品鲜羊肉.jpg', 108, 900, 2100, '/uploads/restaurants/竹叶刷肉店.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (39, '兰蕙餐厅', '北京菜', 175, 3.6, 143, '铁板牛柳（58）', '椒盐虾（118）', '薯泥沙拉（28）', '/uploads/dishes/铁板牛柳.jpg', '/uploads/dishes/椒盐虾.jpg', '/uploads/dishes/薯泥沙拉.jpg', 53, 500, 50, '/uploads/restaurants/兰蕙餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (40, '拾来运转铁锅炖', '东北菜', 4565, 4.6, 3258, '小鸡排骨锅（49）', '拾来运转铁锅炖大鹅（238）', '宽粉（12）', '/uploads/dishes/小鸡排骨锅.jpg', '/uploads/dishes/拾来运转铁锅炖大鹅.jpg', '/uploads/dishes/宽粉.jpg', 75, -600, 1000, '/uploads/restaurants/拾来运转铁锅炖.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (41, '胶东海鲜', '北京菜', 1290, 4.1, 26807, '海肠捞饭（118）', '炸舌头鱼（38）', '皮皮虾（118）', '/uploads/dishes/海肠捞饭.jpg', '/uploads/dishes/炸舌头鱼.jpg', '/uploads/dishes/皮皮虾.jpg', 115, 640, 0, '/uploads/restaurants/胶东海鲜.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (42, '九本居酒屋', '日本菜', 8978, 4.8, 52151, '油梨鳗鱼卷（78）', '厚切三文鱼（59.9）', '雪花牛肉寿喜烧（298）', '/uploads/dishes/油梨鳗鱼卷.jpg', '/uploads/dishes/厚切三文鱼.jpg', '/uploads/dishes/雪花牛肉寿喜烧.jpg', 152, -600, -500, '/uploads/restaurants/九本居酒屋.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (43, '沔湘纪餐厅', '湖北菜', 950, 4.8, 2807, '沔阳三蒸（198）', '擂椒茄子皮蛋（39）', '双椒水库鱼头（298）', '/uploads/dishes/沔阳三蒸.jpg', '/uploads/dishes/擂椒茄子皮蛋.jpg', '/uploads/dishes/双椒水库鱼头.jpg', 112, -550, 0, '/uploads/restaurants/沔湘纪餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (44, '天外天烤鸭店', '北京菜', 736, 3.9, 1283, '京酱肉丝（46）', '精品烤鸭（188）', '贝勒烤肉（68）', '/uploads/dishes/京酱肉丝.jpg', '/uploads/dishes/精品烤鸭.jpg', '/uploads/dishes/贝勒烤肉.jpg', 85, -200, 1400, '/uploads/restaurants/天外天烤鸭店.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (45, '博士居香辣滋味重庆小面', '重庆菜', 403, 4, 1963, '口水鸡（16）', '豌杂面 （18）', '老麻抄手（21）', '/uploads/dishes/口水鸡.jpg', '/uploads/dishes/豌杂面.jpg', '/uploads/dishes/老麻抄手.jpg', 27, 150, 850, '/uploads/restaurants/博士居香辣滋味重庆小面.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (46, '方中山胡辣汤', '北京菜', 807, 4.1, 3287, '牛肉盒子（10）', '传统胡辣汤（12）', '葱油饼（8）', '/uploads/dishes/牛肉盒子.jpg', '/uploads/dishes/传统胡辣汤.jpg', '/uploads/dishes/葱油饼.jpg', 21, 550, 950, '/uploads/restaurants/方中山胡辣汤.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (47, '八旗烤肉', '北京菜', 10290, 4.8, 87167, '炙烤牛肉（56）', '烤五花肉（48）', '烤口蘑（18）', '/uploads/dishes/炙烤牛肉.jpg', '/uploads/dishes/烤五花肉.jpg', '/uploads/dishes/烤口蘑.jpg', 107, 1800, 600, '/uploads/restaurants/八旗烤肉.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (48, '一喜日本料理', '日本菜', 3141, 4.2, 7713, '鳗鱼虾卷（85)', '三文鱼刺身（65）', '绯闻（82）', '/uploads/dishes/鳗鱼虾卷.jpg', '/uploads/dishes/三文鱼刺身.jpg', '/uploads/dishes/绯闻.jpg', 110, 1300, 600, '/uploads/restaurants/一喜日本料理.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (49, '犟骨头', '北京菜', 650, 3.9, 274, '犟骨头（37.5）', '犟心牛腩饭（42）', '酱脊骨（24）', '/uploads/dishes/犟骨头.jpg', '/uploads/dishes/犟心牛腩饭.jpg', '/uploads/dishes/酱脊骨.jpg', 35, 300, 0, '/uploads/restaurants/犟骨头.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (50, '北京东方红酒楼', '湘菜', 2480, 4.2, 6129, '剁椒鱼头（139）', '小炒黄牛肉（99）', '老面馒头（9）', '/uploads/dishes/剁椒鱼头.jpg', '/uploads/dishes/小炒黄牛肉.jpg', '/uploads/dishes/老面馒头.jpg', 200, -300, 2100, '/uploads/restaurants/北京东方红酒楼.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (51, '白鹿江西餐厅', '江西菜', 1755, 4.2, 6209, '井冈山烟笋炒肉（46）', '瓦罐汤（22）', '糯香排骨（48）', '/uploads/dishes/井冈山烟笋炒肉.jpg', '/uploads/dishes/瓦罐汤.jpg', '/uploads/dishes/糯香排骨.jpg', 74, 900, 800, '/uploads/restaurants/白鹿江西餐厅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (52, '鱼籽村秘制拌饭', '韩国菜', 956, 4.4, 746, '原味鱼籽拌饭（19）', '蒜香芝士鱼籽拌饭（36)', '微辣鱼籽拌饭（22）', '/uploads/dishes/原味鱼籽拌饭.jpg', '/uploads/dishes/蒜香芝士鱼籽拌饭.jpg', '/uploads/dishes/微辣鱼籽拌饭.jpg', 28, 400, 900, '/uploads/restaurants/鱼籽村秘制拌饭.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (53, '禾谷园', '东北菜', 198, 3.8, 316, '宫保鸡丁（32）', '清炒大虾仁（58）', '猪肉大葱饺子（8）', '/uploads/dishes/宫保鸡丁.jpg', '/uploads/dishes/清炒大虾仁.jpg', '/uploads/dishes/猪肉大葱饺子.jpg', 34, -400, 1000, '/uploads/restaurants/禾谷园.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (54, '梨花盏核桃碳烤肉', '韩国菜', 4880, 4.6, 5607, '韩式烤肠（45）', '梨花盏家庭拌肉（52）', '鲜嫩大片鸡腿（38）', '/uploads/dishes/韩式烤肠.jpg', '/uploads/dishes/梨花盏家庭拌肉.jpg', '/uploads/dishes/鲜嫩大片鸡腿.jpg', 74, 500, 900, '/uploads/restaurants/梨花盏核桃碳烤肉.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (55, '梧桐欣雨金渔川菜万州烤鱼家常菜', '川菜', 2055, 4.4, 27266, '麻辣味烤鱼（168）', '香辣味烤鱼（168）', '辣子鸡（62.8）', '/uploads/dishes/麻辣味烤鱼.jpg', '/uploads/dishes/香辣味烤鱼.jpg', '/uploads/dishes/辣子鸡.jpg', 118, -200, 1000, '/uploads/restaurants/梧桐欣雨金渔川菜万州烤鱼家常菜.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (56, '辣香居梁记干锅鸭头', '北京菜', 794, 4.7, 3315, '梁记全家福（198）', '精品老鸭汤（98）', '干锅鸭头（98）', '/uploads/dishes/梁记全家福.jpg', '/uploads/dishes/精品老鸭汤.jpg', '/uploads/dishes/干锅鸭头.jpg', 66, 500, 900, '/uploads/restaurants/辣香居梁记干锅鸭头.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (57, '伊豆野菜村', '日本菜', 7257, 4.5, 24999, '寿喜锅（128）', '上脑（268）', '牛肩（128）', '/uploads/dishes/寿喜锅.jpg', '/uploads/dishes/上脑.jpg', '/uploads/dishes/牛肩.jpg', 158, 200, -500, '/uploads/restaurants/伊豆野菜村.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (58, '十里香川菜', '川菜', 459, 4.3, 144, '精品酸菜鱼（52）', '拍黄瓜（16）', '京酱肉丝（42）', '/uploads/dishes/精品酸菜鱼.jpg', '/uploads/dishes/拍黄瓜.jpg', '/uploads/dishes/京酱肉丝.jpg', 55, -300, 1200, '/uploads/restaurants/十里香川菜.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (59, '海底捞火锅', '川菜', 43308, 4.5, 15509, '招牌虾滑（68）', '血旺（40）', '内蒙草原羔羊肉（62）', '/uploads/dishes/招牌虾滑.jpg', '/uploads/dishes/血旺.jpg', '/uploads/dishes/内蒙草原羔羊肉.jpg', 115, 0, -500, '/uploads/restaurants/海底捞火锅.jpg');
INSERT INTO `restaurant` (`id`, `name`, `cuisine_type`, `popularity`, `evaluation`, `number_of_view`, `dishes_name(price)`, `dishes_name1(price)`, `dishes_name2(price)`, `dishes_image`, `dishes_image1`, `dishes_image2`, `average_price_perperson`, `x`, `y`, `image_url`) VALUES (60, '珍滋味海鲜火锅酒家', '北京菜', 1008, 4.8, 6758, '招牌佛跳墙火锅（358）', '招牌瑶柱粥（78）', '龙虾海鲜拼盘（498）', '/uploads/dishes/招牌佛跳墙火锅.jpg', '/uploads/dishes/招牌瑶柱粥.jpg', '/uploads/dishes/龙虾海鲜拼盘.jpg', 333, -1000, 1000, '/uploads/restaurants/珍滋味海鲜火锅酒家.jpg');
COMMIT;

-- ----------------------------
-- Table structure for restaurant_favorite
-- ----------------------------
DROP TABLE IF EXISTS `restaurant_favorite`;
CREATE TABLE `restaurant_favorite` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `restaurant_id` int NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_restaurant_user_favorite` (`restaurant_id`,`user_id`),
  KEY `idx_restaurant_favorite_user_id` (`user_id`),
  KEY `idx_restaurant_favorite_restaurant_id` (`restaurant_id`),
  CONSTRAINT `restaurant_favorite_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `restaurant_favorite_ibfk_2` FOREIGN KEY (`restaurant_id`) REFERENCES `restaurant` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of restaurant_favorite
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for restaurant_comment
-- ----------------------------
DROP TABLE IF EXISTS `restaurant_comment`;
CREATE TABLE `restaurant_comment` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `restaurant_id` int NOT NULL,
  `content` text NOT NULL,
  `rating` float NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_restaurant_comment_user_id` (`user_id`),
  KEY `idx_restaurant_comment_restaurant_id` (`restaurant_id`),
  CONSTRAINT `restaurant_comment_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `restaurant_comment_ibfk_2` FOREIGN KEY (`restaurant_id`) REFERENCES `restaurant` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of restaurant_comment
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for user_cart
-- ----------------------------
DROP TABLE IF EXISTS `user_cart`;
CREATE TABLE `user_cart` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `dish_name` varchar(255) NOT NULL,
  `dish_price` decimal(10,2) NOT NULL,
  `dish_image` varchar(255) DEFAULT NULL,
  `restaurant_id` int NOT NULL,
  `restaurant_name` varchar(255) NOT NULL,
  `quantity` int NOT NULL DEFAULT 1,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `idx_user_cart_user_id` (`user_id`),
  KEY `idx_user_cart_restaurant_id` (`restaurant_id`),
  CONSTRAINT `user_cart_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `user_cart_ibfk_2` FOREIGN KEY (`restaurant_id`) REFERENCES `restaurant` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of user_cart
-- ----------------------------
BEGIN;
COMMIT;

-- ----------------------------
-- Table structure for restaurant_rating
-- ----------------------------
DROP TABLE IF EXISTS `restaurant_rating`;
CREATE TABLE `restaurant_rating` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `restaurant_id` INT NOT NULL,
  `user_id` INT NOT NULL,
  `rating` DECIMAL(2,1) NOT NULL,
  `created_at` TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_user_restaurant` (`user_id`, `restaurant_id`),
  INDEX `idx_restaurant_id` (`restaurant_id`),
  INDEX `idx_user_id` (`user_id`),
  CONSTRAINT `restaurant_rating_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`user_id`) ON DELETE CASCADE,
  CONSTRAINT `restaurant_rating_ibfk_2` FOREIGN KEY (`restaurant_id`) REFERENCES `restaurant` (`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- ----------------------------
-- Records of restaurant_rating
-- ----------------------------
BEGIN;
COMMIT;
