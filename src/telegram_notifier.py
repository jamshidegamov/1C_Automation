"""
Telegram notification sender
"""
import asyncio
from telegram import Bot
from datetime import datetime

class TelegramNotifier:
    """Send notifications via Telegram"""
    
    def __init__(self):
        self.bot_token = "8205194593:AAGkFR6w18LvrOoRRkHF5PrX2sDNt5UWvE4"
        self.chat_id = "5464153075"
        self.bot = Bot(token=self.bot_token)
    
    async def send_message(self, message, parse_mode='Markdown'):
        """Send text message"""
        try:
            await self.bot.send_message(
                chat_id=self.chat_id,
                text=message,
                parse_mode=parse_mode
            )
            print("✓ Telegram notification sent")
            return True
        except Exception as e:
            print(f"❌ Telegram error: {e}")
            return False
    
    async def send_success(self, file_name, rows_processed):
        """Send success notification"""
        message = f"""
✅ *Report Processing Complete*

📁 File: `{file_name}`
📊 Rows processed: *{rows_processed:,}*
🕐 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

✓ Data loaded to PostgreSQL
✓ Ready to view in Power BI
        """
        await self.send_message(message)
    
    async def send_error(self, file_name, error):
        """Send error notification"""
        message = f"""
❌ *Processing Error*

📁 File: `{file_name}`
⚠️ Error: {error}
🕐 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Please check the logs for details.
        """
        await self.send_message(message)
    
    async def send_daily_summary(self, stats):
        """Send daily summary"""
        message = f"""
📊 *Daily Report Summary*

📁 Files processed: *{stats.get('files', 0)}*
📊 Total rows: *{stats.get('rows', 0):,}*
✅ Successful: *{stats.get('success', 0)}*
❌ Errors: *{stats.get('errors', 0)}*
🕐 Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

💡 Check Power BI for detailed analysis
        """
        await self.send_message(message)
    
    def notify(self, message):
        """Sync wrapper for sending messages"""
        asyncio.run(self.send_message(message))