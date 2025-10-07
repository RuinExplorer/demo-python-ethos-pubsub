#
# Holds System - this code simulates a registration applying holds in batch
#
import time
from ethos import Ethos

API_KEY = ''

def main():
    print('Starting holds system')

    ethos = Ethos(API_KEY)

    print('Waiting for at least 10 change notifications in Ethos Integration')
    
    while True:
        
        record_count = ethos.get_count_notifications()
        
        if record_count >= 10:
            data = ethos.get_ten_notifications()

            if data and len(data) > 0:
                process_change_notifications(data)
            else:
                print('No change notifications available')
            ##print('Waiting for at least {records} records to queue...\n'.format(records=10))
        
        wait_seconds = 5
        print('Still waiting for at least {records} records to queue...'.format(records=10))
        time.sleep(wait_seconds)

def process_change_notifications(data):
    print('Received {count} change notifications'.format(count=len(data)))
    for index, d in enumerate(data, start=1):
        parking_ticket = d['content']
        print('{index} Hold Applied for {first} {last}, License Plate: {plate}'
            .format(index=index,first=parking_ticket['firstName'],last=parking_ticket['lastName'],plate=parking_ticket['licensePlate']))

if __name__ == '__main__':
    main()
