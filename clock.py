import datetime
import time

def main():
    """
    1時間ごとに現在時刻をコンソールに出力します。
    """
    print("時刻表示を開始します。1時間ごとに現在時刻を表示します。", flush=True)
    print("このプログラムを停止するには、Ctrl+C を押してください。", flush=True)

    while True:
        current_time = datetime.datetime.now()
        formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S")
        print(f"現在時刻: {formatted_time}", flush=True)

        # 1時間 (3600秒) 待機
        time.sleep(3600)

if __name__ == "__main__":
    main()
