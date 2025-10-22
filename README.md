# 🤖 Autonomous Wall-Finishing Robot Control System

An intelligent path planning and coverage optimization system for autonomous wall-finishing robots. This system generates optimal trajectories for robots to efficiently cover wall surfaces while avoiding obstacles like windows and doors.

## ✨ Features

- **🎯 Intelligent Path Planning**: Zigzag coverage algorithm with obstacle avoidance
- **🖥️ Interactive Web Interface**: Modern, responsive UI for configuration and visualization
- **📊 Real-time Analytics**: Performance metrics, coverage statistics, and efficiency tracking
- **🗄️ Data Persistence**: SQLite database for trajectory storage and analysis
- **🔌 REST API**: Full API endpoints for integration with other systems
- **📈 Performance Monitoring**: Processing time analysis and optimization insights

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd wall_robot
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r tests/requirements.txt
   ```

4. **Run the application**
   ```bash
   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Open your browser**
   Navigate to `http://localhost:8000`

## 🎮 Usage

### Web Interface

1. **Configure Wall Parameters**
   - Set wall width and height (in meters)
   - Adjust step size for path resolution
   - Add obstacles (windows, doors, etc.)

2. **Generate Path**
   - Click "🚀 Generate Path" to create optimized trajectory
   - View real-time visualization on the canvas
   - Use play/pause/reset controls

3. **Analyze Performance**
   - View path length, coverage percentage
   - Monitor processing time and efficiency
   - Access historical trajectory data

### API Endpoints

- `GET /` - Main web interface
- `POST /generate_trajectory` - Generate new robot paths
- `GET /trajectory/{id}` - Retrieve specific trajectory
- `GET /trajectories` - List trajectories with filtering
- `GET /trajectories/stats` - Performance statistics
- `GET /trajectories/performance` - Search by performance

## 🏗️ Architecture

```
wall_robot/
├── app/
│   ├── main.py          # FastAPI application
│   ├── db.py            # Database operations
│   ├── planner.py       # Path planning algorithms
│   ├── models.py        # Pydantic models
│   └── static/
│       ├── index.html   # Web interface
│       └── app.js       # Frontend JavaScript
├── tests/
│   ├── test_api.py      # API tests
│   └── requirements.txt # Dependencies
└── README.md
```

## 🔧 Configuration

### Wall Parameters
- **Width/Height**: Wall dimensions in meters
- **Step Size**: Resolution of the coverage grid (smaller = more precise)
- **Obstacles**: Rectangular obstacles with position and dimensions

### Performance Tuning
- Adjust step size for speed vs. precision trade-off
- Monitor processing time in the analytics dashboard
- Use caching for repeated similar configurations

## 📊 Database Schema

The system uses SQLite with the following key tables:

- **trajectory**: Stores generated paths with metadata
- **Performance tracking**: Processing time, coverage metrics
- **Indexing**: Optimized queries for wall dimensions and performance

## 🧪 Testing

Run the test suite:
```bash
python -m pytest tests/
```

## 📈 Performance Metrics

- **Coverage Percentage**: Percentage of wall area covered
- **Path Length**: Total distance of the robot trajectory
- **Processing Time**: Algorithm execution time
- **Efficiency**: Coverage per unit time

## 🔮 Future Enhancements

- [ ] Advanced obstacle shapes (circular, polygonal)
- [ ] Multi-robot coordination
- [ ] Machine learning optimization
- [ ] 3D wall surface support
- [ ] Real-time robot control integration

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation in the `/docs` folder
- Review the API documentation at `/docs` when running the server

---

**Built with ❤️ for autonomous robotics**
