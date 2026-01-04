/**
 * ECharts 图表绘制函数
 * 包括K线图、雷达图、预测图、指标图等
 */

const chartInstances = {};

/**
 * 初始化ECharts实例
 */
function getChartInstance(elementId) {
    if (!chartInstances[elementId]) {
        const element = document.getElementById(elementId);
        chartInstances[elementId] = echarts.init(element, 'light');
        window.addEventListener('resize', () => {
            chartInstances[elementId].resize();
        });
    }
    return chartInstances[elementId];
}

/**
 * 绘制K线走势图
 */
function drawCandleChart(historyData, indicatorData) {
    const chart = getChartInstance('candleChart');
    
    // 准备数据
    const dates = [];
    const openData = [];
    const closeData = [];
    const highData = [];
    const lowData = [];
    const volumes = [];
    
    const ma5Data = [];
    const ma10Data = [];
    const ma20Data = [];
    
    historyData.forEach((item, index) => {
        dates.push(item.trade_date);
        openData.push(item.open);
        closeData.push(item.close);
        highData.push(item.high);
        lowData.push(item.low);
        volumes.push(item.volume);
        
        if (indicatorData && indicatorData[index]) {
            const indicator = indicatorData[index];
            ma5Data.push(indicator.ma5);
            ma10Data.push(indicator.ma10);
            ma20Data.push(indicator.ma20);
        }
    });
    
    const option = {
        title: {
            text: '股票K线走势',
            textStyle: { fontSize: 14, fontWeight: 'bold' }
        },
        backgroundColor: 'transparent',
        tooltip: {
            trigger: 'axis',
            axisPointer: { type: 'cross' }
        },
        legend: {
            data: ['K线', 'MA5', 'MA10', 'MA20'],
            left: 'center',
            bottom: 10
        },
        grid: [
            { left: '10%', right: '10%', top: '15%', height: '65%' },
            { left: '10%', right: '10%', top: '82%', height: '15%' }
        ],
        xAxis: [
            {
                type: 'category',
                data: dates,
                gridIndex: 0,
                boundaryGap: false,
                axisLine: { onZero: false }
            },
            {
                type: 'category',
                data: dates,
                gridIndex: 1,
                boundaryGap: false
            }
        ],
        yAxis: [
            {
                type: 'value',
                gridIndex: 0,
                scale: true
            },
            {
                type: 'value',
                gridIndex: 1,
                scale: true
            }
        ],
        series: [
            {
                name: 'K线',
                type: 'candlestick',
                data: historyData.map(item => 
                    [item.open, item.close, item.low, item.high]
                ),
                xAxisIndex: 0,
                yAxisIndex: 0,
                itemStyle: {
                    color: '#ec0000',
                    color0: '#00da3c',
                    borderColor: '#8A0000',
                    borderColor0: '#008F28'
                }
            },
            {
                name: 'MA5',
                type: 'line',
                data: ma5Data,
                xAxisIndex: 0,
                yAxisIndex: 0,
                smooth: true,
                lineStyle: { color: '#FF6B6B', width: 2 }
            },
            {
                name: 'MA10',
                type: 'line',
                data: ma10Data,
                xAxisIndex: 0,
                yAxisIndex: 0,
                smooth: true,
                lineStyle: { color: '#4ECDC4', width: 2 }
            },
            {
                name: 'MA20',
                type: 'line',
                data: ma20Data,
                xAxisIndex: 0,
                yAxisIndex: 0,
                smooth: true,
                lineStyle: { color: '#FFD93D', width: 2 }
            },
            {
                name: '成交量',
                type: 'bar',
                data: volumes,
                xAxisIndex: 1,
                yAxisIndex: 1,
                itemStyle: { color: 'rgba(102, 126, 234, 0.5)' }
            }
        ]
    };
    
    chart.setOption(option);
}

/**
 * 绘制潜力值雷达图
 */
function drawRadarChart(scoresData) {
    const chart = getChartInstance('radarChart');
    
    const option = {
        title: {
            text: '潜力值评分雷达图',
            textStyle: { fontSize: 14, fontWeight: 'bold' }
        },
        backgroundColor: 'transparent',
        radar: {
            indicator: [
                { name: '趋势', max: 100 },
                { name: '动量', max: 100 },
                { name: '成交量', max: 100 },
                { name: '财务', max: 100 }
            ],
            shape: 'polygon',
            splitNumber: 4,
            name: {
                textStyle: {
                    color: '#999'
                }
            },
            splitLine: {
                lineStyle: {
                    color: ['#eee', '#ddd', '#ccc', '#bbb']
                }
            },
            axisLine: {
                lineStyle: {
                    color: '#999'
                }
            }
        },
        series: [
            {
                name: '潜力值',
                type: 'radar',
                data: [
                    {
                        value: [
                            scoresData.trend_score,
                            scoresData.momentum_score,
                            scoresData.volume_score,
                            scoresData.financial_score
                        ],
                        name: '综合评分'
                    }
                ],
                itemStyle: {
                    color: 'rgba(102, 126, 234, 0.8)'
                },
                lineStyle: {
                    color: 'rgba(102, 126, 234, 0.8)',
                    width: 2
                },
                areaStyle: {
                    color: 'rgba(102, 126, 234, 0.3)'
                }
            }
        ]
    };
    
    chart.setOption(option);
}

/**
 * 绘制趋势预测图
 */
function drawPredictionChart(predictionData) {
    const chart = getChartInstance('predictionChart');
    
    const predictions = [
        {
            name: 'MA预测',
            value: predictionData.ma_prediction.change
        },
        {
            name: '线性回归',
            value: predictionData.lr_prediction.change
        },
        {
            name: 'MACD预测',
            value: predictionData.macd_prediction.change
        },
        {
            name: '综合预测',
            value: predictionData.predicted_change_pct
        }
    ];
    
    const option = {
        title: {
            text: '趋势预测对比',
            textStyle: { fontSize: 14, fontWeight: 'bold' }
        },
        backgroundColor: 'transparent',
        tooltip: {
            trigger: 'axis',
            formatter: '{b0}: {c0:.2f}%'
        },
        grid: {
            left: '10%',
            right: '10%',
            bottom: '10%',
            top: '20%',
            containLabel: true
        },
        xAxis: {
            type: 'category',
            data: predictions.map(p => p.name),
            axisLine: { lineStyle: { color: '#999' } }
        },
        yAxis: {
            type: 'value',
            name: '预期涨跌幅 (%)',
            axisLine: { lineStyle: { color: '#999' } },
            splitLine: { lineStyle: { color: '#eee' } }
        },
        series: [
            {
                data: predictions.map(p => p.value),
                type: 'bar',
                itemStyle: {
                    color: function(params) {
                        return params.value > 0 ? '#4caf50' : '#f44336';
                    }
                },
                label: {
                    show: true,
                    position: 'top',
                    formatter: '{c:.2f}%'
                }
            }
        ]
    };
    
    chart.setOption(option);
}

/**
 * 绘制技术指标图表
 */
function drawIndicatorChart(indicatorData) {
    const chart = getChartInstance('indicatorChart');
    
    const dates = [];
    const closeData = [];
    const rsiData = [];
    const ma5Data = [];
    
    indicatorData.forEach(item => {
        dates.push(item.trade_date);
        closeData.push(item.close);
        rsiData.push(item.rsi);
        ma5Data.push(item.ma5);
    });
    
    const option = {
        title: {
            text: '技术指标走势',
            textStyle: { fontSize: 14, fontWeight: 'bold' }
        },
        backgroundColor: 'transparent',
        tooltip: {
            trigger: 'axis'
        },
        legend: {
            data: ['收盘价', 'MA5', 'RSI'],
            left: 'center',
            bottom: 10
        },
        grid: [
            { left: '10%', right: '10%', top: '15%', height: '55%' },
            { left: '10%', right: '10%', top: '72%', height: '20%' }
        ],
        xAxis: [
            {
                type: 'category',
                data: dates,
                gridIndex: 0,
                boundaryGap: false
            },
            {
                type: 'category',
                data: dates,
                gridIndex: 1,
                boundaryGap: false
            }
        ],
        yAxis: [
            {
                type: 'value',
                gridIndex: 0,
                name: '价格',
                nameLocation: 'middle',
                nameGap: 40
            },
            {
                type: 'value',
                gridIndex: 1,
                name: 'RSI',
                nameLocation: 'middle',
                nameGap: 40,
                min: 0,
                max: 100
            }
        ],
        series: [
            {
                name: '收盘价',
                type: 'line',
                data: closeData,
                xAxisIndex: 0,
                yAxisIndex: 0,
                smooth: true,
                lineStyle: { color: '#667eea', width: 2 }
            },
            {
                name: 'MA5',
                type: 'line',
                data: ma5Data,
                xAxisIndex: 0,
                yAxisIndex: 0,
                smooth: true,
                lineStyle: { color: '#ff7675', width: 1, type: 'dashed' }
            },
            {
                name: 'RSI',
                type: 'line',
                data: rsiData,
                xAxisIndex: 1,
                yAxisIndex: 1,
                smooth: true,
                lineStyle: { color: '#00b894', width: 2 }
            }
        ]
    };
    
    chart.setOption(option);
}
