async def process_all_files(self):
    """Process all files in input folder"""
    logger.info("Starting file processing...")
    print("="*60)
    print("1C Report Automation")
    print("="*60)
    print()
    
    files = self.processor.find_new_files()
    
    if not files:
        logger.info("No files found")
        print("No files found in input folder")
        return
    
    stats = {'files': 0, 'rows': 0, 'success': 0, 'errors': 0}
    
    for file_path in files:
        try:
            print(f"\nProcessing: {file_path.name}")
            logger.info(f"Processing: {file_path.name}")
            
            # Process file
            df = self.processor.process_file(file_path)
            
            if df is not None:
                # Detect report type based on columns
                columns = [col.lower() for col in df.columns.tolist()]
                
                # Check if it's a daily sales report
                if 'day' in columns and 'total' in columns:
                    table_name = 'daily_sales'
                    print(f"  → Detected: Daily Sales Report")
                    
                    # Map the cleaned column names to match the table
                    # The columns are already cleaned by file_processor.clean_data()
                    # Just make sure they match the table structure
                    
                # Check if it's a shipment report
                elif 'sender_code' in columns and 'receiver_code' in columns:
                    table_name = 'reports_data'
                    print(f"  → Detected: Shipment Report")
                    
                else:
                    table_name = 'reports_data'
                    print(f"  → Unknown format, using default table")
                
                # Save to database
                success = self.db.insert_dataframe(df, table_name)
                
                if success:
                    stats['files'] += 1
                    stats['rows'] += len(df)
                    stats['success'] += 1
                    
                    # Send success notification
                    await self.notifier.send_success(file_path.name, len(df))
                    
                    # Archive file
                    self.processor.archive_file(file_path)
                else:
                    stats['errors'] += 1
                    await self.notifier.send_error(file_path.name, "Database insert failed")
            else:
                stats['errors'] += 1
                await self.notifier.send_error(file_path.name, "File read failed")
                
        except Exception as e:
            logger.error(f"Error processing {file_path.name}: {e}")
            stats['errors'] += 1
            await self.notifier.send_error(file_path.name, str(e))
    
    # Send summary
    print()
    print("="*60)
    print("Processing Complete!")
    print(f"Files: {stats['files']}, Rows: {stats['rows']}")
    print(f"Success: {stats['success']}, Errors: {stats['errors']}")
    print("="*60)
    
    await self.notifier.send_daily_summary(stats)
    logger.info(f"Processing complete. Stats: {stats}")