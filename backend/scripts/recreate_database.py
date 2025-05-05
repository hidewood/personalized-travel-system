#!/usr/bin/env python
"""
数据库重建脚本
用于快速删除并重新创建study_tour_system数据库，并导入SQL文件
"""
import os
import sys
import argparse
import subprocess
import platform

def colorize(text, color):
    """为文本添加颜色（仅在支持ANSI颜色的终端中有效）"""
    colors = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'cyan': '\033[96m',
        'end': '\033[0m'
    }

    # Windows命令提示符不支持ANSI颜色
    if platform.system() == 'Windows' and not os.environ.get('TERM'):
        return text

    return f"{colors.get(color, '')}{text}{colors['end']}"

def run_mysql_command(command, mysql_params, db_name=None):
    """运行MySQL命令"""
    cmd = ['mysql'] + mysql_params
    if db_name:
        cmd.append(db_name)

    try:
        process = subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        stdout, stderr = process.communicate(command)

        if process.returncode != 0:
            return False, stderr
        return True, stdout
    except Exception as e:
        return False, str(e)

def import_sql_file(sql_file, mysql_params, db_name):
    """导入SQL文件"""
    try:
        # 检测文件编码
        encodings = ['utf-8', 'latin1', 'gbk', 'gb2312']
        detected_encoding = None

        # 尝试不同的编码打开文件
        for encoding in encodings:
            try:
                with open(sql_file, 'r', encoding=encoding) as f:
                    # 读取前1000个字符来测试编码
                    f.read(1000)
                    detected_encoding = encoding
                    break
            except UnicodeDecodeError:
                continue

        if detected_encoding is None:
            return False, f"无法检测SQL文件编码，尝试了以下编码: {', '.join(encodings)}"

        print(colorize(f"检测到SQL文件编码: {detected_encoding}", "yellow"))

        # 使用检测到的编码读取文件
        with open(sql_file, 'r', encoding=detected_encoding) as f:
            sql_content = f.read()

        # 添加设置字符集的SQL命令
        sql_content = f"""
SET NAMES utf8mb4;
SET CHARACTER SET utf8mb4;
SET character_set_client = utf8mb4;
SET character_set_connection = utf8mb4;
SET character_set_results = utf8mb4;
SET character_set_server = utf8mb4;
SET collation_connection = utf8mb4_unicode_ci;
SET collation_server = utf8mb4_unicode_ci;

{sql_content}
"""

        # 使用临时文件
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.sql', delete=False) as temp_file:
            temp_file_path = temp_file.name
            temp_file.write(sql_content)

        try:
            # 使用临时文件导入
            cmd = ['mysql'] + mysql_params + [db_name, '--default-character-set=utf8mb4']

            with open(temp_file_path, 'r', encoding='utf-8') as f:
                process = subprocess.Popen(
                    cmd,
                    stdin=f,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    text=True
                )
                stdout, stderr = process.communicate()

            if process.returncode != 0:
                return False, stderr
            return True, stdout
        finally:
            # 删除临时文件
            if os.path.exists(temp_file_path):
                os.unlink(temp_file_path)

    except Exception as e:
        import traceback
        traceback.print_exc()
        return False, str(e)

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='数据库重建脚本')
    parser.add_argument('--sql-file', default=r'C:\4th_semester\data_structure\personalized-travel-system\backend\database\study_tour_system.sql', help='SQL文件路径')
    parser.add_argument('--user', default='root', help='数据库用户名')
    parser.add_argument('--password', default='', help='数据库密码')
    parser.add_argument('--host', default='localhost', help='数据库主机')
    parser.add_argument('--db-name', default='study_tour_system', help='数据库名称')
    parser.add_argument('--skip-drop', action='store_true', help='跳过删除数据库步骤')

    args = parser.parse_args()

    # 如果没有提供密码，提示用户输入
    if not args.password:
        import getpass
        args.password = getpass.getpass("请输入MySQL密码: ")

    # 显示脚本信息
    print(colorize("\n数据库重建脚本", "cyan"))
    print(colorize("===========================================", "cyan"))
    print(colorize(f"数据库名称: {args.db_name}", "yellow"))
    print(colorize(f"SQL文件路径: {args.sql_file}", "yellow"))
    print(colorize("===========================================", "cyan"))
    print()

    # 检查SQL文件是否存在
    if not os.path.exists(args.sql_file):
        print(colorize(f"错误: SQL文件 '{args.sql_file}' 不存在!", "red"))
        return 1

    # 构建MySQL连接参数
    mysql_params = [f"-h{args.host}", f"-u{args.user}"]
    if args.password:
        # 注意：在某些MySQL版本中，密码和-p之间不能有空格
        mysql_params.append(f"-p{args.password}")

    # 打印连接信息（不显示密码）
    connection_info = f"使用 {args.user}@{args.host} 连接到MySQL"
    print(colorize(connection_info, "yellow"))

    # 删除数据库（如果不跳过）
    if not args.skip_drop:
        print(colorize(f"正在删除数据库 '{args.db_name}'...", "yellow"))
        success, output = run_mysql_command(f"DROP DATABASE IF EXISTS {args.db_name};", mysql_params)
        if not success:
            print(colorize(f"警告: 删除数据库时出错: {output}", "yellow"))
            print(colorize("继续执行...", "yellow"))
        else:
            print(colorize("数据库删除成功!", "green"))

    # 创建数据库
    print(colorize(f"正在创建数据库 '{args.db_name}'...", "yellow"))
    create_db_command = f"""
    CREATE DATABASE IF NOT EXISTS {args.db_name}
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;
    """
    success, output = run_mysql_command(create_db_command, mysql_params)
    if not success:
        print(colorize(f"错误: 创建数据库时出错: {output}", "red"))
        return 1
    else:
        print(colorize("数据库创建成功!", "green"))

    # 导入SQL文件
    print(colorize(f"正在导入SQL文件 '{args.sql_file}'...", "yellow"))
    success, output = import_sql_file(args.sql_file, mysql_params, args.db_name)
    if not success:
        print(colorize(f"错误: 导入SQL文件时出错: {output}", "red"))
        return 1
    else:
        print(colorize("SQL文件导入成功!", "green"))

    # 询问是否优化AUTO_INCREMENT值
    optimize_auto_increment = input(colorize("是否优化表的AUTO_INCREMENT值？(y/n): ", "yellow")).strip().lower()
    if optimize_auto_increment == 'y':
        print(colorize("正在优化AUTO_INCREMENT值...", "yellow"))

        # 获取所有表名
        tables_query = "SHOW TABLES;"
        success, output = run_mysql_command(tables_query, mysql_params, args.db_name)

        if success:
            # 解析表名
            tables = [line.strip() for line in output.split('\n') if line.strip()]
            # 移除表头
            if tables and tables[0].startswith('Tables_in_'):
                tables = tables[1:]

            # 优化每个表的AUTO_INCREMENT值
            for table in tables:
                # 检查表是否有主键
                pk_query = f"SHOW KEYS FROM {table} WHERE Key_name = 'PRIMARY';"
                success, pk_output = run_mysql_command(pk_query, mysql_params, args.db_name)

                if not success or not pk_output.strip():
                    print(colorize(f"  跳过表 '{table}': 没有主键", "yellow"))
                    continue

                # 获取主键列名
                pk_lines = [line.strip() for line in pk_output.split('\n') if line.strip()]
                if len(pk_lines) < 2:  # 至少应该有表头和一行数据
                    print(colorize(f"  跳过表 '{table}': 无法确定主键", "yellow"))
                    continue

                # 解析主键列名（假设第4列是Column_name）
                pk_parts = pk_lines[1].split('\t')
                if len(pk_parts) < 4:
                    print(colorize(f"  跳过表 '{table}': 无法解析主键信息", "yellow"))
                    continue

                pk_column = pk_parts[4] if len(pk_parts) > 4 else pk_parts[3]

                # 检查表是否有数据
                count_query = f"SELECT COUNT(*) FROM {table};"
                success, count_output = run_mysql_command(count_query, mysql_params, args.db_name)

                if not success:
                    print(colorize(f"  跳过表 '{table}': 无法获取记录数", "yellow"))
                    continue

                # 解析记录数
                count_lines = [line.strip() for line in count_output.split('\n') if line.strip()]
                if len(count_lines) < 2:
                    print(colorize(f"  跳过表 '{table}': 无法解析记录数", "yellow"))
                    continue

                record_count = int(count_lines[1])

                if record_count == 0:
                    # 表没有数据，重置AUTO_INCREMENT为1
                    reset_query = f"ALTER TABLE {table} AUTO_INCREMENT = 1;"
                    success, output = run_mysql_command(reset_query, mysql_params, args.db_name)
                    if success:
                        print(colorize(f"  表 '{table}' 没有数据，AUTO_INCREMENT值已重置为1", "green"))
                    else:
                        print(colorize(f"  警告: 无法重置表 '{table}' 的AUTO_INCREMENT值: {output}", "yellow"))
                else:
                    # 表有数据，设置AUTO_INCREMENT为最大ID+1
                    max_id_query = f"SELECT MAX({pk_column}) FROM {table};"
                    success, max_id_output = run_mysql_command(max_id_query, mysql_params, args.db_name)

                    if not success:
                        print(colorize(f"  跳过表 '{table}': 无法获取最大ID", "yellow"))
                        continue

                    # 解析最大ID
                    max_id_lines = [line.strip() for line in max_id_output.split('\n') if line.strip()]
                    if len(max_id_lines) < 2:
                        print(colorize(f"  跳过表 '{table}': 无法解析最大ID", "yellow"))
                        continue

                    try:
                        max_id = int(max_id_lines[1])
                        next_id = max_id + 1

                        # 设置AUTO_INCREMENT为最大ID+1
                        reset_query = f"ALTER TABLE {table} AUTO_INCREMENT = {next_id};"
                        success, output = run_mysql_command(reset_query, mysql_params, args.db_name)
                        if success:
                            print(colorize(f"  表 '{table}' 有 {record_count} 条记录，AUTO_INCREMENT值已设置为 {next_id}", "green"))
                        else:
                            print(colorize(f"  警告: 无法设置表 '{table}' 的AUTO_INCREMENT值: {output}", "yellow"))
                    except ValueError:
                        print(colorize(f"  跳过表 '{table}': 最大ID不是数字", "yellow"))

            print(colorize("AUTO_INCREMENT值优化完成!", "green"))
        else:
            print(colorize(f"警告: 无法获取表列表: {output}", "yellow"))
            print(colorize("继续执行...", "yellow"))

    # 设置权限
    print(colorize("正在设置数据库权限...", "yellow"))
    grant_command = f"""
    GRANT ALL PRIVILEGES ON {args.db_name}.* TO '{args.user}'@'{args.host}';
    FLUSH PRIVILEGES;
    """
    success, output = run_mysql_command(grant_command, mysql_params)
    if not success:
        print(colorize(f"警告: 设置权限时出错: {output}", "yellow"))
        print(colorize("继续执行...", "yellow"))
    else:
        print(colorize("权限设置成功!", "green"))

    print()
    print(colorize("===========================================", "cyan"))
    print(colorize(f"数据库 '{args.db_name}' 重建完成!", "green"))
    print(colorize("可以使用以下命令连接到数据库:", "cyan"))
    password_param = "-p" if args.password else ""
    print(colorize(f"mysql -h{args.host} -u{args.user} {password_param} {args.db_name}", "yellow"))
    print(colorize("===========================================", "cyan"))

    return 0

if __name__ == "__main__":
    sys.exit(main())
