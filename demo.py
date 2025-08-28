#!/usr/bin/env python3
"""
Kiddios Demo Script
Creates sample data and demonstrates the application features
"""

import os
import sys
from pathlib import Path

# Add backend directory to Python path
backend_dir = Path(__file__).parent / 'backend'
sys.path.insert(0, str(backend_dir))

def create_demo_data():
    """Create sample users and content for demonstration"""
    try:
        from app import app, db
        from models import User, Video, Comment, ParentalControl, Follow
        from werkzeug.security import generate_password_hash
        import random

        with app.app_context():
            print("🎭 Creating demo data...")

            # Create demo users
            demo_users = [
                {
                    'username': 'alex_kid',
                    'email': 'alex@kiddios.demo',
                    'age': 10,
                    'parent_email': 'parent.alex@example.com',
                    'avatar': 'A',
                    'bio': 'Hi! I love drawing and playing games! 🎨🎮'
                },
                {
                    'username': 'sarah_artist',
                    'email': 'sarah@kiddios.demo',
                    'age': 9,
                    'parent_email': 'parent.sarah@example.com',
                    'avatar': 'S',
                    'bio': 'Art is my passion! I draw everything! 🖍️'
                },
                {
                    'username': 'mike_gamer',
                    'email': 'mike@kiddios.demo',
                    'age': 11,
                    'parent_email': 'parent.mike@example.com',
                    'avatar': 'M',
                    'bio': 'Gaming enthusiast and Minecraft builder! 🏗️'
                },
                {
                    'username': 'lily_dancer',
                    'email': 'lily@kiddios.demo',
                    'age': 8,
                    'parent_email': 'parent.lily@example.com',
                    'avatar': 'L',
                    'bio': 'I love dancing and making dance videos! 💃'
                }
            ]

            users = []
            for user_data in demo_users:
                # Check if user exists
                existing = User.query.filter_by(username=user_data['username']).first()
                if existing:
                    users.append(existing)
                    continue

                user = User(
                    username=user_data['username'],
                    email=user_data['email'],
                    age=user_data['age'],
                    parent_email=user_data['parent_email'],
                    avatar=user_data['avatar'],
                    bio=user_data['bio'],
                    is_verified=True
                )
                user.set_password('demo123')

                parental_control = ParentalControl(user=user)
                db.session.add(user)
                db.session.add(parental_control)
                users.append(user)

            db.session.commit()
            print(f"✅ Created {len(users)} demo users")

            # Create sample videos
            sample_videos = [
                {
                    'title': 'My Amazing Art Drawing! 🎨',
                    'description': 'Check out this cool drawing I made with crayons!',
                    'user': users[1],  # sarah_artist
                    'tags': 'art,drawing,colors'
                },
                {
                    'title': 'Minecraft Castle Build 🏰',
                    'description': 'I built an epic castle in Minecraft! It took me 3 days!',
                    'user': users[2],  # mike_gamer
                    'tags': 'minecraft,gaming,building'
                },
                {
                    'title': 'Dance Party Moves 💃',
                    'description': 'Learning the floss dance! Who wants to dance with me?',
                    'user': users[3],  # lily_dancer
                    'tags': 'dance,fun,music'
                },
                {
                    'title': 'My Pet Hamster 🐹',
                    'description': 'Meet Mr. Fluffy! He\'s so cute and loves running on his wheel!',
                    'user': users[0],  # alex_kid
                    'tags': 'pets,animals,hamster'
                },
                {
                    'title': 'Rainbow Science Experiment 🌈',
                    'description': 'Made a rainbow with water and a flashlight! Science is awesome!',
                    'user': users[1],  # sarah_artist
                    'tags': 'science,experiment,rainbow'
                }
            ]

            videos = []
            for video_data in sample_videos:
                video = Video(
                    title=video_data['title'],
                    description=video_data['description'],
                    filename='demo_video.mp4',
                    file_path='/uploads/demo_video.mp4',
                    thumbnail_path='/static/images/video-placeholder.png',
                    user_id=video_data['user'].id,
                    tags=video_data['tags'],
                    is_approved=True,
                    views_count=random.randint(10, 100)
                )
                db.session.add(video)
                videos.append(video)

            db.session.commit()
            print(f"✅ Created {len(videos)} demo videos")

            # Create some follows
            for i, user in enumerate(users):
                # Each user follows 2 other random users
                follow_targets = random.sample([u for u in users if u != user], 2)
                for target in follow_targets:
                    existing = Follow.query.filter_by(
                        follower_id=user.id,
                        followed_id=target.id
                    ).first()
                    if not existing:
                        follow = Follow(follower_id=user.id, followed_id=target.id)
                        db.session.add(follow)

            db.session.commit()
            print("✅ Created follow relationships")

            # Create some comments
            comments_data = [
                ("This is amazing! 😍", users[0], videos[1]),
                ("So cool! I want to try this!", users[2], videos[0]),
                ("Love your hamster! What's his name?", users[3], videos[3]),
                ("Great dance moves! 💃", users[1], videos[2]),
                ("Minecraft is the best game ever!", users[3], videos[1])
            ]

            for comment_text, commenter, video in comments_data:
                comment = Comment(
                    content=comment_text,
                    user_id=commenter.id,
                    video_id=video.id
                )
                db.session.add(comment)

            db.session.commit()
            print("✅ Created demo comments")

            print("\n🎉 Demo data created successfully!")
            print("\n📋 Demo Accounts:")
            for user_data in demo_users:
                print(f"   👤 {user_data['username']} (age {user_data['age']})")
                print(f"      Password: demo123")
                print(f"      Bio: {user_data['bio']}")
                print()

            print("🚀 You can now:")
            print("   - Login with any demo account")
            print("   - Explore videos in the feed")
            print("   - Try the search functionality")
            print("   - Upload your own videos")
            print("   - Change your profile picture")
            print("   - Send messages to other users")

            return True

    except Exception as e:
        print(f"❌ Failed to create demo data: {e}")
        return False

def main():
    """Main demo function"""
    print("🎭 Kiddios Demo Setup")
    print("=" * 50)

    if create_demo_data():
        print("\n✅ Demo setup completed successfully!")
        print("🌐 Open http://localhost:5000 in your browser to explore!")
    else:
        print("\n❌ Demo setup failed. Please check the error messages above.")
        sys.exit(1)

if __name__ == '__main__':
    main()