#!/usr/bin/env python3
import os
import subprocess
from datetime import datetime
import gzip
import shutil

def backup_database():
    """Backup PostgreSQL database"""
    db_name = os.getenv('DATABASE_NAME', 'ai_memory_os')
    db_user = os.getenv('DATABASE_USER', 'user')
    db_host = os.getenv('DATABASE_HOST', 'localhost')
    db_port = os.getenv('DATABASE_PORT', '5432')
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f'backup_{timestamp}.sql'
    compressed_file = f'backup_{timestamp}.sql.gz'
    
    # Create backup
    cmd = f'pg_dump -h {db_host} -p {db_port} -U {db_user} -d {db_name} > {backup_file}'
    subprocess.run(cmd, shell=True, check=True)
    
    # Compress backup
    with open(backup_file, 'rb') as f_in:
        with gzip.open(compressed_file, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
    
    # Remove uncompressed file
    os.remove(backup_file)
    
    print(f'Backup created: {compressed_file}')
    return compressed_file

if __name__ == '__main__':
    backup_database()