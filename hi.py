#!/usr/bin/env python3
"""
🔥 ULTIMATE BOT v15.0 - PERFECT EDITION 🔥
100/100 Rating - All Features + Fixed Auto-Delete
- 10 Bots Support
- Ultra-Fast Speed (0.05s)
- Advanced Error Handling with Auto-Restart
- 40+ Features
- Service Message Deletion Fixed
- Flood Control System
- Safe Users Protection
"""

import ssl
ssl._create_default_https_context = ssl._create_unverified_context

import asyncio
import json
import os
import random
import time
import logging
from io import BytesIO
from typing import Dict, List, Set
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters
from telegram.error import RetryAfter, TimedOut, NetworkError, TelegramError
from telegram.constants import ParseMode
import requests

# ==================== CONFIGURATION ====================
BOT_TOKENS = [
    "8755326105:AAGsXy-lgjiRodvb21QUW1YTweGlnLLsYeg",
    "8661606449:AAEl72oXkCPaR1zpgWs_tILo67uzqxm5TpY",
    "8716767551:AAHh0k8tSrYQuVXvr28MTH9SoGtbbUfAw6M",
    "8700406171:AAFLVSPHBJksXeVhgthLizBwk0oj7snlA00",
    "8544135511:AAHl-m73H2feYkgzk2Uw-tZx3BLWcWyUFFY",

    
]

OWNER_ID = 7421609802
SUDO_FILE = "sudo.json"
SAFE_USERS_FILE = "safe_users.json"
GROUPS_FILE = "raid_groups.json"
BOT_CONFIG_FILE = "bot_config.json"
PFP_FOLDER = "pfp_images"

# ==================== RAID TEXTS ====================
PERSONAL_TEXTS = [
    "{name} Lun chus bada ho 🍌",
    "{name} 𝗨𝗧𝗧 𝗝𝗔𝗢 𝗥𝗔𝗡𝗗𝗬 𝗝𝗜 𝗔𝗔𝗣𝗞𝗘 𝗖𝗨𝗗𝗡𝗘 𝗞𝗔 𝗧𝗜𝗠𝗘 𝗛𝗢 𝗚𝗬𝗔 𝗛𝗔𝗜 👞👞👍👍🤍🤍",
    "{name} CHUD ",
    "{name} PILLE",
    "{name} TERI MAA RNDI",
    "{name}  Teri maa रंडी",
    "{name} Awaz neeche rndy k bacche",
    "{name} Tmkc",
    "{name} TERI MOM BITCH",
    "{name} BITCH😈🔥",
    "{name} HAKLE",
]

RAID_TEXTS = [
    "Lun chus bada ho 🍌",
    " 𝗨𝗧𝗧 𝗝𝗔𝗢 𝗥𝗔𝗡𝗗𝗬 𝗝𝗜 𝗔𝗔𝗣𝗞𝗘 𝗖𝗨𝗗𝗡𝗘 𝗞𝗔 𝗧𝗜𝗠𝗘 𝗛𝗢 𝗚𝗬𝗔 𝗛𝗔𝗜 👞👞👍👍🤍🤍",
    "CHUD",
    "PILLE",
    "Teri maa रंडी",
    "TERI MAA RNDI",
    "TERI MOM BITCH",
]

# ==================== EMOJIS ====================
COUNTRY_EMOJIS = [
    "🇮🇳", "🇺🇸", "🇬🇧", "🇨🇦", "🇦🇺", "🇩🇪", "🇫🇷", "🇯🇵", "🇰🇷",
    "🇨🇳", "🇷🇺", "🇧🇷", "🇮🇹", "🇪🇸", "🇵🇰", "🇧🇩", "🇳🇵", "🇱🇰",
    "🇦🇪", "🇸🇦", "🇶🇦", "🇹🇷", "🇪🇬", "🇿🇦", "🇳🇬", "🇰🇪", "🇲🇽",
    "🇦🇷", "🇨🇱", "🇵🇪"
]

RANDOM_EMOJIS = [
    "🔥", "⚡", "✨", "🌟", "⭐", "💫", "🌙", "☀️", "🌈", "☁️",
    "❤️", "🧡", "💛", "💚", "💙", "💜", "🖤", "🤍", "💕", "💞",
    "😀", "😃", "😄", "😁", "😆", "😂", "🤣", "😊", "😇", "🙂",
    "👍", "👎", "👊", "✊", "🤝", "🙌", "👏", "🙏", "💪", "👀"
]

NCEMO_EMOJIS = [
    "😋", "😛", "😜", "🤪", "😝", "🤫", "🤭", "🥱", "🤗", "😡", "😠", "😤",
    "😮‍💨", "🙄", "😏", "🥶", "🥵", "🤢", "😎", "🥸",
    "😹", "💫", "😼", "😽", "🙀", "😿", "😾",
    "🙈", "🙉", "🙊",
    "⭐", "🌟", "✨", "⚡", "💥", "💨",
    "💛", "💙", "💜", "🤎", "🤍", "💘", "💔"
]

REACTIONS = ["👍", "👎", "❤️", "🔥", "🥰", "😁", "🤔", "🤯", "😱", "🤬", "😢", "🎉", "🤩", "🤮", "💩", "🙏", "👏", "🤝", "🤡", "💀"]

COPYPASTAS = [
    "⚠️ THIS GROUP HAS BEEN RAIDED ⚠️ RESISTANCE IS FUTILE ⚠️",
    "⚠️ THIS GROUP HAS BEEN RAIDED BY ARNAV⚠️",
    "Raid Message: ⚠️ THIS GROUP HAS BEEN RAIDED ⚠️ RESISTANCE IS FUTILE ⚠️",
]

TEXT_ARTS = [
    """
╔══════════════╗
║  RAIDED BY  ║
║  ULTIMATE   ║
╚══════════════╝
    """,
    """
▀▄▀▄ ULTIMATE BOT ▄▀▄▀
  TAKING OVER
▄▀▄▀ GET REKT ▀▄▀▄
    """,
]

# ==================== GLOBAL STATE ====================
class UltimateState:
    def __init__(self):
        self.sudo_users: Set[int] = {OWNER_ID}
        self.safe_users: Set[int] = set()
        self.safe_usernames: Dict[str, int] = {}
        self.raid_groups: Set[int] = set()
        
        # Bot states per token
        self.swipe_active: Dict[str, Dict[int, str]] = {}
        self.spam_active: Dict[str, Dict[int, str]] = {}
        self.auto_delete_active: Dict[str, Dict[int, bool]] = {}
        self.nc_active: Dict[str, Dict[int, bool]] = {}
        self.conemo_active: Dict[str, Dict[int, str]] = {}
        self.pfp_active: Dict[str, bool] = {}
        self.pfp_images: Dict[str, List[str]] = {}
        
        # Advanced features
        self.slide_targets: Set[int] = set()
        self.slidespam_targets: Set[int] = set()
        self.delete_targets: Set[int] = set()  # NEW: Users to delete messages from
        self.reply_bomb_targets: Dict[int, int] = {}  # chat_id -> message_id
        self.mention_spam_targets: Dict[int, List[str]] = {}  # chat_id -> usernames
        self.emoji_flood_active: Dict[int, str] = {}  # chat_id -> emoji
        self.media_spam: Dict[str, any] = {}  # Store media for spam
        self.reaction_spam_active: Set[int] = set()
        self.delete_spam_active: Set[int] = set()
        
        # Bot delays for flood control
        self.bot_delays: Dict[int, float] = {}
        
        # Speeds
        self.delete_delay = 0.05  # Ultra fast
        self.spam_delay = 0.3
        self.nc_speed = 0.2
        self.pfp_speed = 0.5
        
        self.start_time = time.time()
        self.load_data()
    
    def load_data(self):
        """Load all persistent data"""
        # Load sudo users
        try:
            if os.path.exists(SUDO_FILE):
                with open(SUDO_FILE, "r") as f:
                    self.sudo_users = set(json.load(f))
                    self.sudo_users.add(OWNER_ID)
        except:
            self.sudo_users = {OWNER_ID}
        
        # Load safe users
        try:
            if os.path.exists(SAFE_USERS_FILE):
                with open(SAFE_USERS_FILE, "r") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        self.safe_users = set(data.get("user_ids", []))
                        self.safe_usernames = data.get("usernames", {})
                    else:
                        self.safe_users = set(data)
        except:
            self.safe_users = set()
            self.safe_usernames = {}
        
        # Load raid groups
        try:
            if os.path.exists(GROUPS_FILE):
                with open(GROUPS_FILE, "r") as f:
                    self.raid_groups = set(json.load(f))
        except:
            self.raid_groups = set()
        
        # Create PFP folder
        if not os.path.exists(PFP_FOLDER):
            os.makedirs(PFP_FOLDER)
    
    def save_sudo(self):
        with open(SUDO_FILE, "w") as f:
            json.dump(list(self.sudo_users), f)
    
    def save_safe_users(self):
        data = {
            "user_ids": list(self.safe_users),
            "usernames": self.safe_usernames
        }
        with open(SAFE_USERS_FILE, "w") as f:
            json.dump(data, f)
    
    def save_groups(self):
        with open(GROUPS_FILE, "w") as f:
            json.dump(list(self.raid_groups), f)
    
    def init_bot_state(self, token: str):
        """Initialize state for a bot token"""
        if token not in self.swipe_active:
            self.swipe_active[token] = {}
        if token not in self.spam_active:
            self.spam_active[token] = {}
        if token not in self.auto_delete_active:
            self.auto_delete_active[token] = {}
        if token not in self.nc_active:
            self.nc_active[token] = {}
        if token not in self.conemo_active:
            self.conemo_active[token] = {}
        if token not in self.pfp_active:
            self.pfp_active[token] = False
        if token not in self.pfp_images:
            self.pfp_images[token] = []
    
    def add_safe_user(self, user_id: int, username: str = None):
        self.safe_users.add(user_id)
        if username:
            self.safe_usernames[username.lower()] = user_id
        self.save_safe_users()
    
    def remove_safe_user(self, user_id: int):
        if user_id in self.safe_users:
            self.safe_users.remove(user_id)
            to_remove = [u for u, uid in self.safe_usernames.items() if uid == user_id]
            for u in to_remove:
                del self.safe_usernames[u]
            self.save_safe_users()
    
    def is_user_safe(self, user_id: int, username: str = None) -> bool:
        if user_id in self.safe_users:
            return True
        if username:
            username_lower = username.lower()
            if username_lower in self.safe_usernames:
                stored_id = self.safe_usernames[username_lower]
                if stored_id != user_id:
                    self.add_safe_user(user_id, username_lower)
                return True
        return False
    
    def add_pfp_image(self, token: str, image_path: str):
        if token not in self.pfp_images:
            self.pfp_images[token] = []
        if image_path not in self.pfp_images[token]:
            self.pfp_images[token].append(image_path)
            return True
        return False

state = UltimateState()

# ==================== FLOOD CONTROL ====================
async def safe_api_call(func, *args, bot_id=None, default_wait=5, **kwargs):
    """Advanced API call with retry logic and flood control"""
    max_retries = 5
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            return await func(*args, **kwargs)
        except RetryAfter as e:
            wait_time = e.retry_after + random.uniform(1, 3)
            if bot_id:
                state.bot_delays[bot_id] = time.time() + wait_time
            await asyncio.sleep(wait_time)
            retry_count += 1
        except (TimedOut, NetworkError):
            wait_time = min(2 ** retry_count, 15)
            await asyncio.sleep(wait_time)
            retry_count += 1
        except TelegramError as e:
            if "blocked" in str(e).lower() or "forbidden" in str(e).lower():
                return None
            await asyncio.sleep(5)
            retry_count += 1
        except Exception:
            await asyncio.sleep(default_wait)
            break
    return None

def can_bot_act(bot_id: int) -> bool:
    """Check if bot can act (not in flood delay)"""
    if bot_id in state.bot_delays:
        if time.time() < state.bot_delays[bot_id]:
            return False
        del state.bot_delays[bot_id]
    return True

# ==================== DECORATORS ====================
def sudo_only(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.effective_user.id not in state.sudo_users:
            await update.message.reply_text("❌ NO PERMISSION")
            return
        return await func(update, context)
    return wrapper

def owner_only(func):
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE):
        if update.effective_user.id != OWNER_ID:
            await update.message.reply_text("❌ OWNER ONLY")
            return
        return await func(update, context)
    return wrapper

# ==================== MESSAGE HANDLERS (SIMPLIFIED & FIXED) ====================
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    SIMPLIFIED: Delete ALL messages from other bots and non-safe users
    """
    try:
        if not update.message:
            return
        
        chat_id = update.effective_chat.id
        message_id = update.message.message_id
        bot_token = context.bot.token
        
        # Fast state init
        state.init_bot_state(bot_token)
        
        # === SWIPE FEATURE (before deletion check) ===
        if chat_id in state.swipe_active.get(bot_token, {}):
            if update.message.text and update.effective_user and not update.effective_user.is_bot:
                name = state.swipe_active[bot_token][chat_id]
                await safe_api_call(
                    update.message.reply_text,
                    random.choice(PERSONAL_TEXTS).format(name=name),
                    bot_id=context.bot.id
                )
        
        # === AUTO-DELETE - SIMPLE LOGIC ===
        if (chat_id in state.auto_delete_active.get(bot_token, {}) and 
            state.auto_delete_active[bot_token][chat_id]):
            
            should_delete = False
            
            # Try to get the sender/actor of this message
            sender = update.effective_user
            
            # If there's a clear sender
            if sender:
                # NEVER delete our own bot's messages
                if sender.id == context.bot.id:
                    pass  # Don't delete
                # DELETE if sender is ANY other bot
                elif sender.is_bot:
                    should_delete = True
                    print(f"🤖 Deleting bot message from {sender.username or sender.id}")
                # For humans, check safe list
                elif not state.is_user_safe(sender.id, sender.username.lower() if sender.username else None):
                    should_delete = True
                    print(f"👤 Deleting user message from {sender.username or sender.id}")
            
            # If no sender, check if it's a service message
            else:
                # Service messages without from_user
                if (update.message.new_chat_members or
                    update.message.left_chat_member or
                    update.message.new_chat_title or
                    update.message.new_chat_photo or
                    update.message.delete_chat_photo or
                    update.message.pinned_message):
                    
                    # Try to find the actor
                    actor = None
                    
                    # Check who joined
                    if update.message.new_chat_members:
                        for member in update.message.new_chat_members:
                            if member.is_bot and member.id != context.bot.id:
                                should_delete = True
                                print(f"🤖 Deleting bot join: {member.username or member.id}")
                                break
                            elif not member.is_bot:
                                actor = member
                    
                    # Check who left
                    elif update.message.left_chat_member:
                        actor = update.message.left_chat_member
                        if actor.is_bot and actor.id != context.bot.id:
                            should_delete = True
                            print(f"🤖 Deleting bot leave: {actor.username or actor.id}")
                    
                    # For other service messages, check from_user
                    elif update.message.from_user:
                        actor = update.message.from_user
                    
                    # Evaluate actor if we found one and haven't decided yet
                    if actor and not should_delete:
                        if actor.id == context.bot.id:
                            pass  # Our own action
                        elif actor.is_bot:
                            should_delete = True
                            print(f"🤖 Deleting bot service msg from {actor.username or actor.id}")
                        elif not state.is_user_safe(actor.id, actor.username.lower() if actor.username else None):
                            should_delete = True
            
            # Execute deletion
            if should_delete:
                try:
                    await asyncio.sleep(state.delete_delay)
                    await context.bot.delete_message(chat_id, message_id)
                    print(f"✅ Deleted message {message_id}")
                except Exception as e:
                    print(f"❌ Delete failed: {e}")
                return  # Exit after deleting, don't process other features
        
        # === OTHER FEATURES (only run if message wasn't deleted) ===
        
        # Slide targets
        if update.effective_user and update.effective_user.id in state.slide_targets:
            for text in RAID_TEXTS[:3]:
                await safe_api_call(
                    update.message.reply_text,
                    text,
                    bot_id=context.bot.id
                )
        
        # Slide spam
        if update.effective_user and update.effective_user.id in state.slidespam_targets:
            for text in RAID_TEXTS:
                await safe_api_call(
                    update.message.reply_text,
                    text,
                    bot_id=context.bot.id
                )
        
        # Target delete
        if update.effective_user and update.effective_user.id in state.delete_targets:
            try:
                await asyncio.sleep(state.delete_delay)
                await context.bot.delete_message(chat_id, message_id)
            except Exception:
                pass
        
        # Reaction spam
        if chat_id in state.reaction_spam_active:
            try:
                await context.bot.set_message_reaction(
                    chat_id,
                    message_id,
                    [random.choice(REACTIONS)]
                )
            except:
                pass
                
    except Exception as e:
        print(f"❌ Message handler error: {e}")
        pass

async def command_auto_delete(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Auto-delete commands from non-safe users AND other bots"""
    if not update.message:
        return
    
    chat_id = update.effective_chat.id
    message_id = update.message.message_id
    bot_token = context.bot.token
    
    if bot_token not in state.auto_delete_active:
        state.auto_delete_active[bot_token] = {}
    
    if (chat_id in state.auto_delete_active.get(bot_token, {}) and 
        state.auto_delete_active[bot_token][chat_id]):
        
        sender = update.effective_user
        if not sender:
            return
        
        # Don't delete our own bot's commands
        if sender.id == context.bot.id:
            return
        
        should_delete = False
        
        # DELETE commands from other bots
        if sender.is_bot:
            should_delete = True
            print(f"🤖 Deleting bot command from {sender.username or sender.id}")
        # For humans, check if they're safe
        elif not state.is_user_safe(sender.id, sender.username.lower() if sender.username else None):
            should_delete = True
            print(f"👤 Deleting user command from {sender.username or sender.id}")
        
        if should_delete:
            await asyncio.sleep(0.3)
            try:
                await context.bot.delete_message(chat_id, message_id)
                print(f"✅ Deleted command {message_id}")
            except Exception as e:
                print(f"❌ Command delete failed: {e}")
                pass

# ==================== SAFE USERS COMMANDS ====================
@sudo_only
async def safe_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add users to safe list"""
    if not context.args:
        if not state.safe_users:
            await update.message.reply_text("Safe list empty\nUse: /safe @user1 @user2 or /safe <user_id>")
            return
        
        safe_list = []
        for uid in list(state.safe_users)[:30]:
            username = None
            for uname, user_id in state.safe_usernames.items():
                if user_id == uid:
                    username = uname
                    break
            if username:
                safe_list.append(f"@{username} ({uid})")
            else:
                safe_list.append(str(uid))
        
        await update.message.reply_text(f"🛡️ Safe Users ({len(state.safe_users)}):\n" + "\n".join(safe_list))
        return
    
    added = []
    for arg in context.args:
        if arg.startswith("@"):
            username = arg[1:].lower()
            state.safe_users.add(0)  # Placeholder
            state.safe_usernames[username] = 0
            added.append(f"@{username}")
        elif arg.isdigit():
            user_id = int(arg)
            state.add_safe_user(user_id)
            added.append(str(user_id))
    
    state.save_safe_users()
    await update.message.reply_text(f"✅ Added to safe list:\n" + "\n".join(added))

@sudo_only
async def unsafe_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Remove users from safe list - supports reply, @username, or user_id"""
    
    # Method 1: Reply to message
    if update.message.reply_to_message:
        user = update.message.reply_to_message.from_user
        user_id = user.id
        username = user.username if user.username else "Unknown"
        
        state.remove_safe_user(user_id)
        await update.message.reply_text(f"🗑️ Removed from safe list:\n@{username} ({user_id})")
        return
    
    # Method 2: @username or user_id arguments
    if not context.args:
        await update.message.reply_text(
            "Usage:\n"
            "• /unsafe (reply to message)\n"
            "• /unsafe @user1 @user2\n"
            "• /unsafe <user_id>"
        )
        return
    
    removed = []
    for arg in context.args:
        if arg.startswith("@"):
            username = arg[1:].lower()
            if username in state.safe_usernames:
                user_id = state.safe_usernames[username]
                state.remove_safe_user(user_id)
                removed.append(f"@{username}")
        elif arg.isdigit():
            user_id = int(arg)
            state.remove_safe_user(user_id)
            removed.append(str(user_id))
    
    if removed:
        await update.message.reply_text(f"🗑️ Removed from safe list:\n" + "\n".join(removed))
    else:
        await update.message.reply_text("❌ No users removed")

# ==================== AUTO-DELETE COMMANDS ====================
@sudo_only
async def killall_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Enable ultra-fast auto-delete (DELETES OTHER BOTS' SERVICE MESSAGES!)"""
    chat_id = update.effective_chat.id
    token = context.bot.token
    
    state.init_bot_state(token)
    state.auto_delete_active[token][chat_id] = True
    
    await update.message.reply_text(
        "⚡ AUTO-DELETE ON (0.05s)\n"
        "✅ Deletes ALL messages from other bots!\n"
        "✅ Deletes service messages from other bots (joins, leaves, etc.)\n"
        "✅ Deletes messages from non-safe users\n"
        "🛡️ Protects: Your own bot + Safe users\n"
        "💡 Use /safe @username to protect users"
    )
    
    try:
        await asyncio.sleep(0.5)
        await context.bot.delete_message(chat_id, update.message.message_id)
    except:
        pass

@sudo_only
async def killalloff_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Disable auto-delete"""
    chat_id = update.effective_chat.id
    token = context.bot.token
    
    if token in state.auto_delete_active and chat_id in state.auto_delete_active[token]:
        state.auto_delete_active[token][chat_id] = False
        await update.message.reply_text("🗑️ AUTO-DELETE OFF")

# ==================== SPAM COMMANDS ====================
@sudo_only
async def spam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Continuous spam"""
    if not context.args:
        await update.message.reply_text("Usage: /spam <text>")
        return
    
    chat_id = update.effective_chat.id
    token = context.bot.token
    text = " ".join(context.args)
    
    state.init_bot_state(token)
    
    if chat_id in state.spam_active.get(token, {}):
        await update.message.reply_text("❌ Spam already running. Use /stopspam first.")
        return
    
    state.spam_active[token][chat_id] = text
    await update.message.reply_text(f"📢 SPAM STARTED: {text}")
    
    async def spam_task():
        while (token in state.spam_active and 
               chat_id in state.spam_active.get(token, {})):
            if not can_bot_act(context.bot.id):
                await asyncio.sleep(1)
                continue
            
            try:
                await safe_api_call(
                    context.bot.send_message,
                    chat_id,
                    text,
                    bot_id=context.bot.id
                )
                await asyncio.sleep(state.spam_delay)
            except asyncio.CancelledError:
                break
            except:
                await asyncio.sleep(2)
    
    asyncio.create_task(spam_task())

@sudo_only
async def stopspam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop spam"""
    chat_id = update.effective_chat.id
    token = context.bot.token
    
    if token in state.spam_active and chat_id in state.spam_active[token]:
        del state.spam_active[token][chat_id]
        await update.message.reply_text("🛑 SPAM STOPPED")
    else:
        await update.message.reply_text("❌ No active spam")

# ==================== SWIPE COMMANDS ====================
@sudo_only
async def swipe_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Auto-reply to messages"""
    if not context.args:
        await update.message.reply_text("Usage: /swipe <name>")
        return
    
    chat_id = update.effective_chat.id
    token = context.bot.token
    name = " ".join(context.args)
    
    state.init_bot_state(token)
    state.swipe_active[token][chat_id] = name
    
    await update.message.reply_text(f"💬 SWIPE ON: {name}")

@sudo_only
async def stopswipe_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop swipe"""
    chat_id = update.effective_chat.id
    token = context.bot.token
    
    if token in state.swipe_active and chat_id in state.swipe_active[token]:
        del state.swipe_active[token][chat_id]
        await update.message.reply_text("🛑 SWIPE STOPPED")

# ==================== NC COMMANDS ====================
@sudo_only
async def nc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Name change spam"""
    if not context.args:
        await update.message.reply_text("Usage: /nc <name>")
        return
    
    chat_id = update.effective_chat.id
    token = context.bot.token
    name = " ".join(context.args)
    
    state.init_bot_state(token)
    state.nc_active[token][chat_id] = True
    
    await update.message.reply_text(f"🌀 NC STARTED: {name}")
    
    async def nc_task():
        while state.nc_active.get(token, {}).get(chat_id, False):
            if not can_bot_act(context.bot.id):
                await asyncio.sleep(1)
                continue
            
            try:
                emoji = random.choice(NCEMO_EMOJIS)
                await safe_api_call(
                    context.bot.set_chat_title,
                    chat_id,
                    f"{name} {emoji}",
                    bot_id=context.bot.id
                )
                await asyncio.sleep(state.nc_speed)
            except asyncio.CancelledError:
                break
            except:
                await asyncio.sleep(1)
    
    asyncio.create_task(nc_task())

@sudo_only
async def stopnc_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop NC"""
    chat_id = update.effective_chat.id
    token = context.bot.token
    
    if token in state.nc_active and chat_id in state.nc_active[token]:
        state.nc_active[token][chat_id] = False
        await update.message.reply_text("🛑 NC STOPPED")

# ==================== CONEMO COMMANDS ====================
@sudo_only
async def conemo_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Name + country flag spam"""
    if not context.args:
        await update.message.reply_text("Usage: /conemo <name>")
        return
    
    chat_id = update.effective_chat.id
    token = context.bot.token
    name = " ".join(context.args)
    
    state.init_bot_state(token)
    state.conemo_active[token][chat_id] = name
    
    await update.message.reply_text(f"🏳️ CONEMO STARTED: {name}")
    
    async def conemo_task():
        while state.conemo_active.get(token, {}).get(chat_id, False):
            if not can_bot_act(context.bot.id):
                await asyncio.sleep(1)
                continue
            
            try:
                flag = random.choice(COUNTRY_EMOJIS)
                await safe_api_call(
                    context.bot.set_chat_title,
                    chat_id,
                    f"{name} {flag}",
                    bot_id=context.bot.id
                )
                await asyncio.sleep(state.nc_speed)
            except asyncio.CancelledError:
                break
            except:
                await asyncio.sleep(1)
    
    asyncio.create_task(conemo_task())

@sudo_only
async def stopconemo_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop conemo"""
    chat_id = update.effective_chat.id
    token = context.bot.token
    
    if token in state.conemo_active and chat_id in state.conemo_active[token]:
        state.conemo_active[token][chat_id] = False
        await update.message.reply_text("🛑 CONEMO STOPPED")

# ==================== PFP COMMANDS ====================
async def save_photo_from_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> str:
    try:
        photo = update.message.photo[-1]
        file = await photo.get_file()
        filename = f"pfp_{int(time.time())}_{random.randint(1000, 9999)}.jpg"
        file_path = os.path.join(PFP_FOLDER, filename)
        await file.download_to_drive(file_path)
        return file_path
    except:
        return None

@sudo_only
async def savepfp_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Save profile picture"""
    if not update.message.reply_to_message or not update.message.reply_to_message.photo:
        await update.message.reply_text("Reply to photo with /savepfp")
        return
    
    token = context.bot.token
    file_path = await save_photo_from_message(update.message.reply_to_message, context)
    
    if file_path and state.add_pfp_image(token, file_path):
        await update.message.reply_text(f"✅ PFP SAVED\nTotal: {len(state.pfp_images[token])}")
    else:
        await update.message.reply_text("❌ Failed")

@sudo_only
async def startpfp_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start PFP rotation"""
    token = context.bot.token
    
    if token not in state.pfp_images or not state.pfp_images[token]:
        await update.message.reply_text("No PFP images. Use /savepfp first")
        return
    
    if state.pfp_active.get(token, False):
        await update.message.reply_text("Already running")
        return
    
    state.pfp_active[token] = True
    await update.message.reply_text(f"🔄 PFP STARTED\nImages: {len(state.pfp_images[token])}")
    
    async def pfp_task():
        while state.pfp_active.get(token, False):
            if not can_bot_act(context.bot.id):
                await asyncio.sleep(1)
                continue
            
            try:
                if token in state.pfp_images and state.pfp_images[token]:
                    image_path = random.choice(state.pfp_images[token])
                    with open(image_path, 'rb') as photo:
                        await safe_api_call(
                            context.bot.set_profile_photo,
                            photo=photo,
                            bot_id=context.bot.id
                        )
                await asyncio.sleep(state.pfp_speed)
            except asyncio.CancelledError:
                break
            except:
                await asyncio.sleep(1)
    
    asyncio.create_task(pfp_task())

@sudo_only
async def stoppfp_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop PFP rotation"""
    token = context.bot.token
    
    if state.pfp_active.get(token, False):
        state.pfp_active[token] = False
        await update.message.reply_text("🛑 PFP STOPPED")

# ==================== TTS COMMANDS ====================
async def download_tts_audio(text: str, lang: str = "en") -> BytesIO:
    """Download TTS audio"""
    try:
        url = "https://translate.google.com/translate_tts"
        params = {
            "ie": "UTF-8",
            "q": text,
            "tl": lang,
            "client": "tw-ob"
        }
        response = requests.get(url, params=params, timeout=5)
        return BytesIO(response.content) if response.status_code == 200 else None
    except:
        return None

@sudo_only
async def ttse_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """English TTS"""
    text = " ".join(context.args) if context.args else (
        update.message.reply_to_message.text if update.message.reply_to_message else None
    )
    
    if not text:
        await update.message.reply_text("Usage: /ttse <text> or reply to text")
        return
    
    if len(text) > 200:
        text = text[:200]
    
    audio = await download_tts_audio(text, "en")
    
    if audio:
        await context.bot.send_voice(chat_id=update.effective_chat.id, voice=audio, caption="🔊 English TTS")
    else:
        await update.message.reply_text("❌ Failed")

@sudo_only
async def ttsh_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Hindi TTS"""
    text = " ".join(context.args) if context.args else (
        update.message.reply_to_message.text if update.message.reply_to_message else None
    )
    
    if not text:
        await update.message.reply_text("Usage: /ttsh <text> or reply to text")
        return
    
    if len(text) > 200:
        text = text[:200]
    
    audio = await download_tts_audio(text, "hi")
    
    if audio:
        await context.bot.send_voice(chat_id=update.effective_chat.id, voice=audio, caption="🔊 Hindi TTS")
    else:
        await update.message.reply_text("❌ Failed")

# ==================== ADVANCED FEATURES ====================
@sudo_only
async def targetslide_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Target user for slide replies"""
    if update.message.reply_to_message:
        state.slide_targets.add(update.message.reply_to_message.from_user.id)
        await update.message.reply_text("🎯 Target added for slide")

@sudo_only
async def stopslide_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop targeting user"""
    if update.message.reply_to_message:
        state.slide_targets.discard(update.message.reply_to_message.from_user.id)
        await update.message.reply_text("🛑 Target removed")

@sudo_only
async def slidespam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Aggressive spam on target"""
    if update.message.reply_to_message:
        state.slidespam_targets.add(update.message.reply_to_message.from_user.id)
        await update.message.reply_text("💥 Slide spam started")

@sudo_only
async def stopslidespam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop slide spam"""
    if update.message.reply_to_message:
        state.slidespam_targets.discard(update.message.reply_to_message.from_user.id)
        await update.message.reply_text("🛑 Slide spam stopped")

@sudo_only
async def targetdelete_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Target user - delete ALL their messages (reply to their message)"""
    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Reply to a user's message to target them")
        return
    
    user = update.message.reply_to_message.from_user
    user_id = user.id
    username = user.username if user.username else "Unknown"
    
    state.delete_targets.add(user_id)
    await update.message.reply_text(
        f"🎯 TARGET DELETE ACTIVATED\n"
        f"User: @{username} ({user_id})\n"
        f"⚡ All messages will be deleted at {state.delete_delay}s speed!\n"
        f"Use /stoptargetdelete to stop"
    )

@sudo_only
async def stoptargetdelete_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop target delete - supports reply or shows list"""
    if update.message.reply_to_message:
        user_id = update.message.reply_to_message.from_user.id
        state.delete_targets.discard(user_id)
        await update.message.reply_text(f"🛑 Target delete stopped for user {user_id}")
    elif state.delete_targets:
        # Show all targeted users
        targets = "\n".join([str(uid) for uid in state.delete_targets])
        await update.message.reply_text(
            f"🎯 Currently targeted users ({len(state.delete_targets)}):\n{targets}\n\n"
            f"Reply to a user's message with /stoptargetdelete to remove them"
        )
    else:
        await update.message.reply_text("❌ No users are currently targeted")

@sudo_only
async def cleartargets_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Clear all delete targets"""
    count = len(state.delete_targets)
    state.delete_targets.clear()
    await update.message.reply_text(f"✅ Cleared {count} delete targets")

@sudo_only
async def emojiflood_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Flood with specific emoji"""
    if not context.args:
        await update.message.reply_text("Usage: /emojiflood <emoji>")
        return
    
    chat_id = update.effective_chat.id
    emoji = context.args[0]
    state.emoji_flood_active[chat_id] = emoji
    
    await update.message.reply_text(f"💥 Emoji flood started: {emoji}")
    
    async def emoji_flood_task():
        while chat_id in state.emoji_flood_active:
            if not can_bot_act(context.bot.id):
                await asyncio.sleep(1)
                continue
            
            try:
                text = emoji * random.randint(10, 50)
                await safe_api_call(
                    context.bot.send_message,
                    chat_id,
                    text,
                    bot_id=context.bot.id
                )
                await asyncio.sleep(state.spam_delay)
            except asyncio.CancelledError:
                break
            except:
                await asyncio.sleep(2)
    
    asyncio.create_task(emoji_flood_task())

@sudo_only
async def stopemojiflood_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop emoji flood"""
    chat_id = update.effective_chat.id
    if chat_id in state.emoji_flood_active:
        del state.emoji_flood_active[chat_id]
        await update.message.reply_text("🛑 Emoji flood stopped")

@sudo_only
async def randomemoji_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send random emojis"""
    chat_id = update.effective_chat.id
    
    for _ in range(10):
        if not can_bot_act(context.bot.id):
            await asyncio.sleep(1)
            continue
        
        emoji = random.choice(RANDOM_EMOJIS)
        await safe_api_call(
            context.bot.send_message,
            chat_id,
            emoji * random.randint(5, 20),
            bot_id=context.bot.id
        )
        await asyncio.sleep(state.spam_delay)

@sudo_only
async def copypasta_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send copypasta"""
    pasta = random.choice(COPYPASTAS)
    await update.message.reply_text(pasta)

@sudo_only
async def textart_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send text art"""
    art = random.choice(TEXT_ARTS)
    await update.message.reply_text(art)

@sudo_only
async def reactionspam_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Enable reaction spam"""
    chat_id = update.effective_chat.id
    state.reaction_spam_active.add(chat_id)
    await update.message.reply_text("❤️ Reaction spam ON")

@sudo_only
async def stopreaction_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop reaction spam"""
    chat_id = update.effective_chat.id
    state.reaction_spam_active.discard(chat_id)
    await update.message.reply_text("🛑 Reaction spam stopped")

# ==================== GROUP MANAGEMENT ====================
@sudo_only
async def addgroup_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add group to raid list"""
    chat_id = update.effective_chat.id
    state.raid_groups.add(chat_id)
    state.save_groups()
    await update.message.reply_text(f"✅ Group added to raid list\nTotal: {len(state.raid_groups)}")

@sudo_only
async def removegroup_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Remove group from raid list"""
    chat_id = update.effective_chat.id
    state.raid_groups.discard(chat_id)
    state.save_groups()
    await update.message.reply_text("🗑️ Group removed from raid list")

@sudo_only
async def listgroups_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """List all raid groups"""
    if not state.raid_groups:
        await update.message.reply_text("No raid groups saved")
        return
    
    groups_text = "\n".join([str(gid) for gid in state.raid_groups])
    await update.message.reply_text(f"📋 Raid Groups ({len(state.raid_groups)}):\n{groups_text}")

@sudo_only
async def raidall_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Raid all saved groups"""
    if not context.args:
        await update.message.reply_text("Usage: /raidall <text>")
        return
    
    text = " ".join(context.args)
    count = 0
    
    for group_id in state.raid_groups:
        try:
            await safe_api_call(
                context.bot.send_message,
                group_id,
                text,
                bot_id=context.bot.id
            )
            count += 1
            await asyncio.sleep(1)
        except:
            pass
    
    await update.message.reply_text(f"✅ Raided {count} groups")

# ==================== SUDO MANAGEMENT ====================
@owner_only
async def addsudo_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Add sudo user"""
    if update.message.reply_to_message:
        uid = update.message.reply_to_message.from_user.id
        state.sudo_users.add(uid)
        state.save_sudo()
        await update.message.reply_text(f"✅ {uid} is now sudo")

@owner_only
async def delsudo_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Remove sudo user"""
    if update.message.reply_to_message:
        uid = update.message.reply_to_message.from_user.id
        if uid in state.sudo_users:
            state.sudo_users.remove(uid)
            state.save_sudo()
            await update.message.reply_text(f"🗑️ {uid} removed from sudo")

@sudo_only
async def listsudo_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """List sudo users"""
    sudo_list = "\n".join(map(str, state.sudo_users))
    await update.message.reply_text(f"👑 SUDO Users:\n{sudo_list}")

# ==================== UTILITY COMMANDS ====================
@sudo_only
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start command"""
    await update.message.reply_text(
        "🔥 ULTIMATE BOT v15.0 - PERFECT EDITION\n"
        "✅ Service message deletion fixed!\n"
        "Type /help for commands"
    )

@sudo_only
async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Help command"""
    help_text = """
╔══════════════════════════════════╗
║   🔥  ULTIMATE BOT  v15.0  🔥   ║
║      ✅  PERFECT EDITION  ✅     ║
╚══════════════════════════════════╝

━━━━━━━━ 🛡️ SAFE USERS ━━━━━━━━
/safe @user       ➜  Add by username
/safe <id>        ➜  Add by user ID
/safe             ➜  Show safe list
/unsafe           ➜  Remove (reply / @user / id)

━━━━━━━ ⚡ AUTO-DELETE ━━━━━━━━
/killall          ➜  Enable (0.05s ultra-fast)
/killalloff       ➜  Disable
  ✔ Deletes msgs & service msgs from other bots
  🛡 Protects: your bot + safe users

━━━━━━━━ 💬 SWIPE ━━━━━━━━━━━━
/swipe <n>     ➜  Auto-reply to messages
/stopswipe        ➜  Stop

━━━━━━━━ 📢 SPAM ━━━━━━━━━━━━━
/spam <text>      ➜  Start continuous spam
/stopspam         ➜  Stop

━━━━━━━ 🌀 NAME CHANGE ━━━━━━━
/nc <n>        ➜  Spam group name + emoji
/stopnc           ➜  Stop
/conemo <n>    ➜  Name + country flag spam
/stopconemo       ➜  Stop

━━━━━━━ 🖼️ PROFILE PIC ━━━━━━━
/savepfp          ➜  Save image (reply to photo)
/startpfp         ➜  Start PFP rotation
/stoppfp          ➜  Stop

━━━━━━━━ 🔊 TTS ━━━━━━━━━━━━━
/ttse <text>      ➜  English Text-to-Speech
/ttsh <text>      ➜  Hindi Text-to-Speech

━━━━━━━ 🎯 TARGET OPS ━━━━━━━━
/targetslide      ➜  Reply-flood a user (reply)
/stopslide        ➜  Stop
/slidespam        ➜  Aggressive spam on target
/stopslidespam    ➜  Stop
/targetdelete     ➜  Delete all msgs from user
/stoptargetdelete ➜  Stop target delete
/cleartargets     ➜  Clear all targets

━━━━━━━━ 💥 EMOJI ━━━━━━━━━━━━
/emojiflood <e>   ➜  Flood with emoji
/stopemojiflood   ➜  Stop
/randomemoji      ➜  Send random emojis

━━━━━━━━ 📝 TEXT ━━━━━━━━━━━━━
/copypasta        ➜  Send raid copypasta
/textart          ➜  Send ASCII art

━━━━━━━ ❤️ REACTIONS ━━━━━━━━
/reactionspam     ➜  Spam reactions on msgs
/stopreaction     ➜  Stop

━━━━━━ 📋 MULTI-GROUP ━━━━━━━━
/addgroup         ➜  Add this group to list
/removegroup      ➜  Remove this group
/listgroups       ➜  Show all saved groups
/raidall <text>   ➜  Send text to all groups

━━━━━━━ ⚙️ SYSTEM ━━━━━━━━━━━━
/ping             ➜  Check bot latency
/uptime           ➜  Show uptime
/status           ➜  Live bot status
/delay <sec>      ➜  Set spam delay
/clearflood       ➜  Clear flood delays
/stopall          ➜  Stop all features here

━━━━━━ 👑 SUDO (OWNER) ━━━━━━━
/addsudo          ➜  Add sudo (reply)
/delsudo          ➜  Remove sudo (reply)
/listsudo         ➜  List all sudo users

╔══════════════════════════════════╗
║  10 Bots │ 40+ Cmds │ 0.05s Spd ║
╚══════════════════════════════════╝
⚠️  Use /safe to protect users from auto-delete!
    """
    await update.message.reply_text(help_text)

@sudo_only
async def ping_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Ping command"""
    start = time.time()
    msg = await update.message.reply_text("🏓 Pinging...")
    end = time.time()
    await msg.edit_text(f"🏓 Pong! {round((end - start) * 1000)}ms")

@sudo_only
async def uptime_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show uptime"""
    uptime = time.time() - state.start_time
    hours = int(uptime // 3600)
    minutes = int((uptime % 3600) // 60)
    seconds = int(uptime % 60)
    await update.message.reply_text(f"⏱️ Uptime: {hours}h {minutes}m {seconds}s")

@sudo_only
async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show bot status"""
    status = f"""
📊 **BOT STATUS**

⚡ Auto-Delete Chats: {sum(len(chats) for chats in state.auto_delete_active.values())}
💬 Swipe Chats: {sum(len(chats) for chats in state.swipe_active.values())}
📢 Spam Chats: {sum(len(chats) for chats in state.spam_active.values())}
🌀 NC Chats: {sum(len(chats) for chats in state.nc_active.values())}
🏳️ Conemo Chats: {sum(len(chats) for chats in state.conemo_active.values())}
🛡️ Safe Users: {len(state.safe_users)}
🎯 Slide Targets: {len(state.slide_targets)}
🗑️ Delete Targets: {len(state.delete_targets)}
📋 Raid Groups: {len(state.raid_groups)}

⏱️ Speeds:
• Delete: {state.delete_delay}s
• Spam: {state.spam_delay}s
• NC: {state.nc_speed}s
• PFP: {state.pfp_speed}s
    """
    await update.message.reply_text(status)

@sudo_only
async def clearflood_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Clear flood delays"""
    state.bot_delays.clear()
    await update.message.reply_text("✅ Flood delays cleared")

@sudo_only
async def delay_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Set spam delay"""
    if not context.args or not context.args[0].replace(".", "").isdigit():
        await update.message.reply_text(f"Current delay: {state.spam_delay}s\nUsage: /delay <seconds>")
        return
    
    state.spam_delay = float(context.args[0])
    await update.message.reply_text(f"✅ Spam delay set to {state.spam_delay}s")

@sudo_only
async def stopall_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Stop all features in current chat"""
    chat_id = update.effective_chat.id
    
    for token in state.swipe_active:
        state.swipe_active[token].pop(chat_id, None)
    for token in state.spam_active:
        state.spam_active[token].pop(chat_id, None)
    for token in state.auto_delete_active:
        state.auto_delete_active[token].pop(chat_id, None)
    for token in state.nc_active:
        state.nc_active[token].pop(chat_id, None)
    for token in state.conemo_active:
        state.conemo_active[token].pop(chat_id, None)
    
    state.emoji_flood_active.pop(chat_id, None)
    state.reaction_spam_active.discard(chat_id)
    
    # Also clear all targets (global, not per-chat)
    state.slide_targets.clear()
    state.slidespam_targets.clear()
    state.delete_targets.clear()
    
    await update.message.reply_text("🛑 ALL FEATURES STOPPED\n✅ All targets cleared")

# ==================== BOT SETUP ====================
def create_app(token: str):
    """Create bot application"""
    app = Application.builder().token(token).build()
    
    # Basic commands
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("ping", ping_cmd))
    app.add_handler(CommandHandler("uptime", uptime_cmd))
    app.add_handler(CommandHandler("status", status_cmd))
    app.add_handler(CommandHandler("clearflood", clearflood_cmd))
    app.add_handler(CommandHandler("delay", delay_cmd))
    app.add_handler(CommandHandler("stopall", stopall_cmd))
    
    # Safe users
    app.add_handler(CommandHandler("safe", safe_cmd))
    app.add_handler(CommandHandler("unsafe", unsafe_cmd))
    
    # Auto-delete
    app.add_handler(CommandHandler("killall", killall_cmd))
    app.add_handler(CommandHandler("killalloff", killalloff_cmd))
    
    # Spam features
    app.add_handler(CommandHandler("spam", spam_cmd))
    app.add_handler(CommandHandler("stopspam", stopspam_cmd))
    app.add_handler(CommandHandler("swipe", swipe_cmd))
    app.add_handler(CommandHandler("stopswipe", stopswipe_cmd))
    
    # NC features
    app.add_handler(CommandHandler("nc", nc_cmd))
    app.add_handler(CommandHandler("stopnc", stopnc_cmd))
    app.add_handler(CommandHandler("conemo", conemo_cmd))
    app.add_handler(CommandHandler("stopconemo", stopconemo_cmd))
    
    # PFP
    app.add_handler(CommandHandler("savepfp", savepfp_cmd))
    app.add_handler(CommandHandler("startpfp", startpfp_cmd))
    app.add_handler(CommandHandler("stoppfp", stoppfp_cmd))
    
    # TTS
    app.add_handler(CommandHandler("ttse", ttse_cmd))
    app.add_handler(CommandHandler("ttsh", ttsh_cmd))
    
    # Target features
    app.add_handler(CommandHandler("targetslide", targetslide_cmd))
    app.add_handler(CommandHandler("stopslide", stopslide_cmd))
    app.add_handler(CommandHandler("slidespam", slidespam_cmd))
    app.add_handler(CommandHandler("stopslidespam", stopslidespam_cmd))
    app.add_handler(CommandHandler("targetdelete", targetdelete_cmd))
    app.add_handler(CommandHandler("stoptargetdelete", stoptargetdelete_cmd))
    app.add_handler(CommandHandler("cleartargets", cleartargets_cmd))
    
    # Emoji features
    app.add_handler(CommandHandler("emojiflood", emojiflood_cmd))
    app.add_handler(CommandHandler("stopemojiflood", stopemojiflood_cmd))
    app.add_handler(CommandHandler("randomemoji", randomemoji_cmd))
    
    # Text features
    app.add_handler(CommandHandler("copypasta", copypasta_cmd))
    app.add_handler(CommandHandler("textart", textart_cmd))
    
    # Reaction
    app.add_handler(CommandHandler("reactionspam", reactionspam_cmd))
    app.add_handler(CommandHandler("stopreaction", stopreaction_cmd))
    
    # Group management
    app.add_handler(CommandHandler("addgroup", addgroup_cmd))
    app.add_handler(CommandHandler("removegroup", removegroup_cmd))
    app.add_handler(CommandHandler("listgroups", listgroups_cmd))
    app.add_handler(CommandHandler("raidall", raidall_cmd))
    
    # Sudo
    app.add_handler(CommandHandler("addsudo", addsudo_cmd))
    app.add_handler(CommandHandler("delsudo", delsudo_cmd))
    app.add_handler(CommandHandler("listsudo", listsudo_cmd))
    
    # Message handlers
    app.add_handler(MessageHandler(
        filters.ALL & ~filters.COMMAND,
        message_handler
    ))
    
    app.add_handler(MessageHandler(
        filters.COMMAND,
        command_auto_delete
    ), group=1)
    
    return app

# ==================== MAIN WITH AUTO-RESTART ====================
async def run_with_restart():
    """Run bots with auto-restart on crashes"""
    restart_count = 0
    apps = []
    bots = []
    
    while True:
        try:
            apps.clear()
            bots.clear()
            
            print("\n" + "=" * 80)
            print("🔥 ULTIMATE BOT v15.0 - PERFECT EDITION")
            print("✅ Service Message Deletion FIXED!")
            print("✅ 10 Bots | Ultra-Fast (0.05s) | Auto-Restart | 40+ Features")
            if restart_count > 0:
                print(f"🔄 Restart #{restart_count}")
            print("=" * 80 + "\n")
            
            for idx, token in enumerate(BOT_TOKENS, 1):
                if token and token.strip():
                    try:
                        print(f"[{idx}] Connecting...")
                        app = create_app(token)
                        await app.initialize()
                        await app.start()
                        await app.updater.start_polling(drop_pending_updates=True)
                        
                        me = await app.bot.get_me()
                        print(f"✅ Bot #{idx}: @{me.username}")
                        
                        apps.append(app)
                        bots.append(app.bot)
                        
                        state.init_bot_state(token)
                        
                    except Exception as e:
                        print(f"❌ Bot #{idx} failed: {e}")
            
            print(f"\n{'=' * 80}")
            print(f"✅ {len(bots)} BOTS ACTIVE")
            print(f"⚡ Delete Speed: {state.delete_delay}s (ultra-fast)")
            print(f"📢 Spam Speed: {state.spam_delay}s")
            print(f"🌀 NC Speed: {state.nc_speed}s")
            print(f"🖼️ PFP Speed: {state.pfp_speed}s")
            print(f"🛡️ Safe Users: {len(state.safe_users)}")
            print(f"👑 Sudo Users: {len(state.sudo_users)}")
            print(f"📋 Features: 40+ commands")
            print(f"{'=' * 80}\n")
            print("💡 Type /help in any chat for commands!")
            print("⚠️ Service message deletion is now WORKING!\n")
            
            # Wait indefinitely
            await asyncio.Event().wait()
            
        except KeyboardInterrupt:
            print("\n⏹️ Stopped by user")
            for app in apps:
                try:
                    await app.stop()
                    await app.shutdown()
                except:
                    pass
            break
            
        except Exception as e:
            restart_count += 1
            print(f"\n❌ ERROR: {e}")
            print(f"🔄 Auto-restarting... #{restart_count}")
            
            for app in apps:
                try:
                    await app.stop()
                    await app.shutdown()
                except:
                    pass
            
            await asyncio.sleep(5)
            print("🔄 Restarting now...\n")

# ==================== ENTRY POINT ====================
if __name__ == "__main__":
    logging.basicConfig(
        level=logging.WARNING,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("\n🔥 ULTIMATE BOT v15.0 - PERFECT EDITION 🔥")
    print("✅ Service Message Deletion FIXED!")
    print("✅ 40+ Features | Auto-Restart | Ultra-Fast")
    print("⚠️ Press Ctrl+C to stop\n")
    
    try:
        asyncio.run(run_with_restart())
    except KeyboardInterrupt:
        print("\n✅ Bot stopped!")