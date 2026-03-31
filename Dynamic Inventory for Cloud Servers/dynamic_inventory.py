#!/usr/bin/env python3

import boto3
import json

def get_hosts():
    ec2 = boto3.client('ec2')
    response = ec2.describe_instances()

    hosts = []
    for reservation in response['Reservations']:
        for instance in reservation['Instances']:
            if instance['State']['Name'] == "running":
                hosts.append(instance['PublicIpAddress'])

    return hosts

def main():
    hosts = get_hosts()

    inventory = {"all": {"hosts": hosts}}

    print(json.dumps(inventory))

if __name__ == "__main__":
    main()
