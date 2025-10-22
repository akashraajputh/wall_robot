# Test script for Vercel function
import json

# Simulate the handler function
def handler(request):
    """Main handler function for Vercel"""
    try:
        # Get the path from the request
        path = request.get('path', '/')
        
        if path == '/':
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    "message": "Autonomous Wall-Finishing Robot Control System",
                    "status": "running",
                    "version": "1.0.0",
                    "endpoints": {
                        "generate_trajectory": "POST /generate_trajectory",
                        "health": "GET /health"
                    }
                })
            }
        
        elif path == '/health':
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    "status": "healthy",
                    "service": "wall-robot",
                    "uptime": "running"
                })
            }
        
        elif path == '/generate_trajectory':
            # Simple path generation
            wall_width = 5.0
            wall_height = 5.0
            step = 0.1
            
            path_points = []
            for y in range(0, int(wall_height/step) + 1):
                for x in range(0, int(wall_width/step) + 1):
                    path_points.append([round(x * step, 2), round(y * step, 2)])
            
            return {
                'statusCode': 200,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    "id": 1,
                    "path_length": len(path_points),
                    "processing_time_ms": 10,
                    "coverage_percentage": 100.0,
                    "path": path_points[:10]  # Return first 10 points for brevity
                })
            }
        
        else:
            return {
                'statusCode': 404,
                'headers': {
                    'Content-Type': 'application/json',
                    'Access-Control-Allow-Origin': '*'
                },
                'body': json.dumps({
                    "error": "Not found",
                    "path": path
                })
            }
    
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Content-Type': 'application/json',
                'Access-Control-Allow-Origin': '*'
            },
            'body': json.dumps({
                "error": "Internal server error",
                "details": str(e)
            })
        }

# Test the function
if __name__ == "__main__":
    # Test different endpoints
    test_cases = [
        {"path": "/"},
        {"path": "/health"},
        {"path": "/generate_trajectory"},
        {"path": "/nonexistent"}
    ]
    
    for test in test_cases:
        print(f"Testing {test['path']}:")
        result = handler(test)
        print(f"Status: {result['statusCode']}")
        print(f"Body: {result['body']}")
        print("-" * 50)
