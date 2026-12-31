from flask import Flask, request, jsonify, make_response
import mysql.connector
import config
import json

def UIDProcessing(target_uuid): #1
    
    return target_uuid