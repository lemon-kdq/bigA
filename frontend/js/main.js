/**
 * 前端主逻辑
 * 处理股票列表、搜索、API调用等
 */

const API_BASE = 'http://localhost:8000/api';
let selectedStock = null;
let stocksCache = [];

// 初始化
document.addEventListener('DOMContentLoaded', () => {
    loadStocksList();
    setupSearchListener();
});

/**
 * 加载股票列表
 */
async function loadStocksList() {
    try {
        const response = await fetch(`${API_BASE}/stocks/list?limit=10`);
        const data = await response.json();
        
        if (data.status === 'success') {
            stocksCache = data.data;
            renderStocksList(data.data);
        }
    } catch (error) {
        console.error('加载股票列表失败:', error);
        document.getElementById('stockList').innerHTML = 
            '<li class="error">加载失败，请检查API服务</li>';
    }
}

/**
 * 渲染股票列表
 */
function renderStocksList(stocks) {
    const listEl = document.getElementById('stockList');
    listEl.innerHTML = stocks.map(stock => `
        <li onclick="selectStock('${stock.ts_code}', '${stock.name}')">
            <strong>${stock.name}</strong>
            <div style="font-size: 12px; color: #999;">
                ${stock.ts_code} | ¥${stock.price.toFixed(2)}
                <span style="color: ${stock.change_pct > 0 ? 'green' : 'red'}">
                    ${stock.change_pct > 0 ? '+' : ''}${stock.change_pct.toFixed(2)}%
                </span>
            </div>
        </li>
    `).join('');
}

/**
 * 搜索股票
 */
function setupSearchListener() {
    const input = document.getElementById('searchInput');
    input.addEventListener('input', debounce(async (e) => {
        const keyword = e.target.value.trim();
        
        if (!keyword) {
            document.getElementById('searchResults').classList.remove('active');
            return;
        }
        
        try {
            const response = await fetch(`${API_BASE}/stocks/search?keyword=${keyword}`);
            const data = await response.json();
            
            if (data.status === 'success' && data.data.length > 0) {
                renderSearchResults(data.data);
            }
        } catch (error) {
            console.error('搜索失败:', error);
        }
    }, 300));
}

/**
 * 渲染搜索结果
 */
function renderSearchResults(results) {
    const resultsEl = document.getElementById('searchResults');
    resultsEl.innerHTML = results.map(result => `
        <li onclick="selectStock('${result.ts_code}', '${result.name}'); 
            document.getElementById('searchInput').value = ''; 
            document.getElementById('searchResults').classList.remove('active');">
            <strong>${result.name}</strong> (${result.ts_code})
        </li>
    `).join('');
    resultsEl.classList.add('active');
}

/**
 * 选择股票
 */
async function selectStock(tsCode, name) {
    selectedStock = tsCode;
    
    // 更新UI
    document.querySelectorAll('.list li').forEach(li => li.classList.remove('active'));
    event.target.closest('li')?.classList.add('active');
    
    // 更新选中股票信息
    document.getElementById('stockCode').textContent = tsCode;
    document.getElementById('stockName').textContent = name;
    
    // 加载数据
    await loadStockData(tsCode);
}

/**
 * 加载选中股票的所有数据
 */
async function loadStockData(tsCode) {
    try {
        // 并行加载多个数据源
        const [historyRes, indicatorsRes, potentialRes, predictionRes, recRes] = 
            await Promise.all([
                fetch(`${API_BASE}/stocks/${tsCode}/history?limit=100`),
                fetch(`${API_BASE}/analysis/${tsCode}/indicators?days=100`),
                fetch(`${API_BASE}/analysis/${tsCode}/potential?days=100`),
                fetch(`${API_BASE}/analysis/${tsCode}/prediction?days=100`),
                fetch(`${API_BASE}/analysis/${tsCode}/recommendation?days=100`)
            ]);
        
        const history = await historyRes.json();
        const indicators = await indicatorsRes.json();
        const potential = await potentialRes.json();
        const prediction = await predictionRes.json();
        const recommendation = await recRes.json();
        
        // 更新页面
        if (history.status === 'success') {
            updateStockInfo(history.data);
            drawCandleChart(history.data, indicators.history);
        }
        
        if (potential.status === 'success') {
            updatePotentialScore(potential);
            drawRadarChart(potential.scores);
        }
        
        if (prediction.status === 'success') {
            drawPredictionChart(prediction.prediction);
        }
        
        if (recommendation.status === 'success') {
            drawRecommendationBox(recommendation);
        }
        
        // 绘制指标图表
        if (indicators.status === 'success') {
            drawIndicatorChart(indicators.history);
        }
        
    } catch (error) {
        console.error('加载股票数据失败:', error);
    }
}

/**
 * 更新股票信息
 */
function updateStockInfo(historyData) {
    if (historyData.length === 0) return;
    
    const latest = historyData[historyData.length - 1];
    document.getElementById('stockPrice').textContent = `¥${latest.close.toFixed(2)}`;
    
    let changePct = latest.change_pct || 0;
    const changePctEl = document.getElementById('stockChange');
    changePctEl.textContent = `${changePct > 0 ? '+' : ''}${changePct.toFixed(2)}%`;
    changePctEl.style.color = changePct > 0 ? 'green' : 'red';
}

/**
 * 更新潜力值显示
 */
function updatePotentialScore(potentialData) {
    const score = potentialData.potential_score;
    const scoreEl = document.getElementById('potentialScore');
    scoreEl.textContent = score.toFixed(0);
    
    // 根据分数改变颜色
    if (score >= 70) {
        scoreEl.style.color = 'green';
    } else if (score >= 50) {
        scoreEl.style.color = 'orange';
    } else {
        scoreEl.style.color = 'red';
    }
}

/**
 * 绘制买卖建议框
 */
function drawRecommendationBox(recData) {
    const data = recData.recommendation;
    const container = document.getElementById('recommendationContent');
    
    let recClass = 'hold';
    if (data.recommendation.includes('买')) {
        recClass = 'buy';
    } else if (data.recommendation.includes('卖')) {
        recClass = 'sell';
    }
    
    container.innerHTML = `
        <div class="rec-card ${recClass}">
            <div class="rec-title">买卖建议</div>
            <div class="rec-value">${data.recommendation}</div>
            <div class="rec-detail">潜力值: ${data.potential_score.toFixed(0)}/100</div>
        </div>
        <div class="rec-card">
            <div class="rec-title">趋势预测</div>
            <div class="rec-value">${data.predicted_direction}</div>
            <div class="rec-detail">预测涨跌: ${data.predicted_change_pct > 0 ? '+' : ''}${data.predicted_change_pct.toFixed(2)}%</div>
            <div class="rec-detail">置信度: ${(data.confidence * 100).toFixed(0)}%</div>
        </div>
        <div class="rec-card">
            <div class="rec-title">评分详情</div>
            <div class="rec-detail">趋势: ${data.detail.trend_score.toFixed(0)}</div>
            <div class="rec-detail">动量: ${data.detail.momentum_score.toFixed(0)}</div>
            <div class="rec-detail">成交量: ${data.detail.volume_score.toFixed(0)}</div>
            <div class="rec-detail">财务: ${data.detail.financial_score.toFixed(0)}</div>
        </div>
    `;
}

/**
 * 防抖函数
 */
function debounce(func, delay) {
    let timeoutId;
    return function(...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func.apply(this, args), delay);
    };
}
