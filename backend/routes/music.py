#!/usr/bin/env python3
"""
音乐API路由
"""

from flask import Blueprint, request, jsonify
from utils.response import success, error
import os

music_bp = Blueprint('music', __name__)

@music_bp.route('', methods=['GET'])
def get_music_list():
    """
    获取可用的背景音乐列表
    """
    try:
        # 模拟音乐数据
        music_list = [
            {
                'filename': 'peaceful_journey.mp3',
                'name': '宁静之旅',
                'duration': 180,  # 3分钟
                'size': 4500000,  # 4.5MB
                'genre': '轻音乐',
                'mood': '宁静'
            },
            {
                'filename': 'adventure_time.mp3',
                'name': '冒险时光',
                'duration': 210,  # 3.5分钟
                'size': 5200000,  # 5.2MB
                'genre': '轻快',
                'mood': '活泼'
            },
            {
                'filename': 'cultural_heritage.mp3',
                'name': '文化传承',
                'duration': 240,  # 4分钟
                'size': 6000000,  # 6MB
                'genre': '古典',
                'mood': '文艺'
            },
            {
                'filename': 'epic_landscape.mp3',
                'name': '壮丽山河',
                'duration': 195,  # 3.25分钟
                'size': 4800000,  # 4.8MB
                'genre': '史诗',
                'mood': '震撼'
            },
            {
                'filename': 'nostalgic_memories.mp3',
                'name': '怀旧回忆',
                'duration': 165,  # 2.75分钟
                'size': 4100000,  # 4.1MB
                'genre': '怀旧',
                'mood': '怀旧'
            },
            {
                'filename': 'spring_breeze.mp3',
                'name': '春风拂面',
                'duration': 200,  # 3.33分钟
                'size': 5000000,  # 5MB
                'genre': '自然',
                'mood': '温馨'
            }
        ]
        
        return success(music_list, 'Music list retrieved successfully')
        
    except Exception as e:
        return error(f'Error retrieving music list: {str(e)}')

@music_bp.route('/<filename>', methods=['GET'])
def get_music_file(filename):
    """
    获取音乐文件
    """
    try:
        # 这里应该返回实际的音乐文件
        # 目前返回一个占位响应
        return success({
            'filename': filename,
            'url': f'/static/music/{filename}',
            'message': 'Music file URL (placeholder)'
        }, 'Music file URL retrieved')
        
    except Exception as e:
        return error(f'Error retrieving music file: {str(e)}')
