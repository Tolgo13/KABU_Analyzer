import { useState, useEffect } from 'react'
import { analyzeStock, simulateStock, type AnalysisResponse, type SimulationResponse } from './api'
import './index.css'

interface HistoryItem {
  ticker: string;
  company_name: string;
  signal: string;
  total_score: number;
}

function App() {
  const [ticker, setTicker] = useState('')
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<AnalysisResponse | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [history, setHistory] = useState<HistoryItem[]>([])
  
  // シミュレーション用ステート
  const [simResult, setSimResult] = useState<SimulationResponse | null>(null)
  const [simulating, setSimulating] = useState(false)

  useEffect(() => {
    const saved = localStorage.getItem('kabu_analyzer_history')
    if (saved) {
      try {
        setHistory(JSON.parse(saved))
      } catch (e) {}
    }
  }, [])

  useEffect(() => {
    localStorage.setItem('kabu_analyzer_history', JSON.stringify(history))
  }, [history])

  const handleSearch = async (searchTicker?: string) => {
    const target = searchTicker || ticker;
    if (!target) return
    if (searchTicker && searchTicker !== ticker) setTicker(searchTicker);
    
    setLoading(true)
    setError(null)
    setResult(null)
    setSimResult(null)
    
    try {
      const data = await analyzeStock(target)
      setResult(data)

      const newItem: HistoryItem = {
        ticker: data.ticker,
        company_name: data.company_name,
        signal: data.signal,
        total_score: data.total_score
      };

      setHistory(prev => {
        const filtered = prev.filter(item => item.ticker !== data.ticker);
        return [newItem, ...filtered].slice(0, 10);
      });
    } catch (err: any) {
      setError(err.message || 'Error fetching analysis')
    } finally {
      setLoading(false)
    }
  }

  const handleSimulate = async () => {
    if (!result?.ticker) return
    setSimulating(true)
    try {
      const data = await simulateStock(result.ticker)
      setSimResult(data)
    } catch (err: any) {
      alert(err.message || 'バックテストの実行に失敗しました。データが不足している可能性があります。')
    } finally {
      setSimulating(false)
    }
  }

  const getSignalClass = (signal: string) => {
    if (signal.includes('BUY')) return 'signal-buy'
    if (signal.includes('SELL')) return 'signal-sell'
    return 'signal-neutral'
  }

  const getSignalLabel = (signal: string) => {
    const labels: Record<string, string> = {
      'STRONG_BUY': '強い買い',
      'BUY': '買い',
      'NEUTRAL': '様子見',
      'SELL': '売り',
      'STRONG_SELL': '強い売り'
    }
    return labels[signal] || signal
  }

  // ファンダメンタル用語のツールチップを付与するヘルパー
  const renderFundamentalReason = (reason: string, index: number) => {
    const terms = [
      { key: 'ROE', desc: '自己資本利益率。企業が株主から預かった資本をいかに効率的に運用して利益を生み出しているかを示す指標です。一般的に10%以上が優良とされます。' },
      { key: 'PER', desc: '株価収益率。企業の利益に対して株価が割高か割安かを示す指標です。一般的に15倍程度が標準とされます。' },
      { key: 'PBR', desc: '株価純資産倍率。企業の純資産に対して株価が割高か割安かを示します。1倍割れは解散価値を下回る割安水準とされます。' }
    ];

    let element: React.ReactNode = reason;
    
    terms.forEach(term => {
      if (typeof element === 'string' && element.includes(term.key)) {
        const parts = element.split(term.key);
        element = (
          <span key={term.key}>
            {parts[0]}
            <span className="tooltip-container">
              <span className="tooltip-highlight">{term.key}</span>
              <span className="tooltip-text">{term.desc}</span>
            </span>
            {parts[1]}
          </span>
        );
      }
    });

    return <li key={index} className="reason-item">{element}</li>;
  };

  // テクニカル分析の理由に図解リンクを付与するヘルパー
  const renderTechnicalReason = (reason: string, index: number) => {
    const hasPattern = reason.includes('パターン');
    return (
      <li key={index} className="reason-item">
        {reason}
        {hasPattern && (
          <a 
            href="#" 
            className="info-link" 
            onClick={(e) => { 
              e.preventDefault(); 
              alert('【初心者向けガイド】\n実際のアプリでは、ここに実際のローソク足チャートの該当箇所（例: 明けの明星が出現した3日間のローソク足）をズームした別ウィンドウや、パターンの解説ページが表示されます。'); 
            }}
          >
            [図解を見る]
          </a>
        )}
      </li>
    );
  };

  return (
    <div className="app-container">
      <header>
        <h1>KABU Analyzer AI</h1>
        <p className="subtitle">マルチエージェントがテクニカル・ファンダメンタル・タイミングを総合判定</p>
      </header>

      <main>
        <div className="search-container">
          <input
            type="text"
            placeholder="銘柄コードを入力 (例: 7203.T, AAPL)"
            value={ticker}
            onChange={(e) => setTicker(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
          />
          <button onClick={() => handleSearch()} disabled={loading || !ticker}>
            {loading ? '分析中...' : 'AI判定を実行'}
          </button>
        </div>
        <p style={{ fontSize: '0.85rem', color: 'var(--text-secondary)', textAlign: 'center', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
          ※日本の株式銘柄を指定する場合は、末尾に「.T」をつけてください（例：285A.T、7203.T）
        </p>

        {history.length > 0 && (
          <div className="history-container">
            <h3 style={{fontSize: '0.9rem', color: 'var(--text-secondary)', marginBottom: '0.8rem'}}>最近の分析履歴</h3>
            <div className="history-list">
              {history.map(item => (
                <div key={item.ticker} className="history-item" onClick={() => handleSearch(item.ticker)}>
                  <div className="history-item-header">
                    <span className="history-company" title={item.company_name}>{item.company_name}</span>
                    <span className="history-ticker">{item.ticker}</span>
                  </div>
                  <div className="history-item-footer">
                    <span className={`signal-badge-small ${getSignalClass(item.signal)}`}>{getSignalLabel(item.signal)}</span>
                    <span className="history-score">{item.total_score}pt</span>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {error && (
          <div className="glass-panel" style={{ textAlign: 'center', color: '#ef4444', borderColor: 'rgba(239, 68, 68, 0.5)' }}>
            <p>{error}</p>
          </div>
        )}

        {result && (
          <div className="dashboard-grid">
            {/* Score & Signal Panel */}
            <div className="glass-panel score-card">
              <h2 style={{ fontSize: '1.4rem', color: '#f8fafc', marginBottom: '0.2rem' }}>
                {result.company_name} <span style={{fontSize: '1rem', color: 'var(--text-secondary)'}}>({result.ticker})</span>
              </h2>
              <div style={{ fontSize: '0.9rem', color: 'var(--text-secondary)', marginBottom: '1rem', textTransform: 'uppercase' }}>総合判定スコア</div>
              <div className={`signal-badge ${getSignalClass(result.signal)}`}>
                {getSignalLabel(result.signal)}
              </div>
              <div className="total-score">{result.total_score} <span style={{fontSize: '1rem', color: 'var(--text-secondary)'}}>pt</span></div>
              <p style={{ marginTop: '0.5rem', fontSize: '0.9rem', color: 'var(--text-secondary)' }}>
                Target Date: {result.target_date}
              </p>
            </div>

            {/* Explanation & Breakdown Panel */}
            <div className="glass-panel explanation-card">
              <h3>AIエージェントによる詳細分析</h3>
              
              <div className="reason-section">
                <h4>📈 テクニカル分析（チャート・ローソク足）</h4>
                <ul className="reason-list">
                  {result.technical_reasons.map((reason, idx) => renderTechnicalReason(reason, idx))}
                </ul>
              </div>

              <div className="reason-section">
                <h4>🏢 ファンダメンタル分析（企業価値・業績）</h4>
                <p style={{fontSize: '0.8rem', color: 'var(--text-secondary)', marginBottom: '0.5rem'}}>
                  ※黄色い点線の用語にマウスを合わせると解説が表示されます。
                </p>
                <ul className="reason-list">
                  {result.fundamental_reasons.map((reason, idx) => renderFundamentalReason(reason, idx))}
                </ul>
              </div>

              <div className="reason-section">
                <h4>⏱️ タイミング分析（市場の過熱感など）</h4>
                <ul className="reason-list">
                  {result.timing_reasons.map((reason, idx) => (
                    <li key={idx} className="reason-item">{reason}</li>
                  ))}
                </ul>
              </div>

              <h4 style={{ marginTop: '1rem', color: 'var(--text-secondary)' }}>エージェント別スコア内訳</h4>
              <div className="score-breakdown">
                <div className="breakdown-item">
                  <div className="breakdown-label">テクニカル</div>
                  <div className={`breakdown-value ${result.technical_score > 0 ? 'text-green' : result.technical_score < 0 ? 'text-red' : ''}`}>
                    {result.technical_score > 0 ? '+' : ''}{result.technical_score}
                  </div>
                </div>
                <div className="breakdown-item">
                  <div className="breakdown-label">ファンダメンタル</div>
                  <div className={`breakdown-value ${result.fundamental_score > 0 ? 'text-green' : result.fundamental_score < 0 ? 'text-red' : ''}`}>
                    {result.fundamental_score > 0 ? '+' : ''}{result.fundamental_score}
                  </div>
                </div>
                <div className="breakdown-item">
                  <div className="breakdown-label">タイミング</div>
                  <div className={`breakdown-value ${result.timing_score > 0 ? 'text-green' : result.timing_score < 0 ? 'text-red' : ''}`}>
                    {result.timing_score > 0 ? '+' : ''}{result.timing_score}
                  </div>
                </div>
              </div>
              
              {/* Backtest Section */}
              <div className="reason-section" style={{ marginTop: '2rem', border: '1px solid var(--accent-blue)', background: 'rgba(59, 130, 246, 0.05)' }}>
                <h4 style={{ borderBottom: 'none', marginBottom: '0' }}>🔄 バックテスト (過去1年間)</h4>
                <p style={{fontSize: '0.85rem', color: 'var(--text-secondary)', marginBottom: '1rem'}}>
                  現在のテクニカル・タイミングロジックを用いて、過去1年間模擬取引を行った場合の結果をシミュレーションします。
                </p>
                
                {!simResult ? (
                  <button 
                    onClick={handleSimulate} 
                    disabled={simulating}
                    style={{ background: 'rgba(59, 130, 246, 0.2)', border: '1px solid var(--accent-blue)', width: '100%' }}
                  >
                    {simulating ? 'シミュレーション実行中...' : '過去1年間のバックテストを実行'}
                  </button>
                ) : (
                  <div className="simulation-result">
                    <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
                      <div className="glass-panel" style={{ flex: 1, padding: '1rem', textAlign: 'center' }}>
                        <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>仮想初期資金</div>
                        <div style={{ fontSize: '1.2rem' }}>¥{simResult.initial_cash.toLocaleString()}</div>
                      </div>
                      <div className="glass-panel" style={{ flex: 1, padding: '1rem', textAlign: 'center' }}>
                        <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>最終評価額</div>
                        <div style={{ fontSize: '1.2rem', color: simResult.final_value > simResult.initial_cash ? '#34d399' : '#f87171' }}>
                          ¥{simResult.final_value.toLocaleString()}
                        </div>
                      </div>
                      <div className="glass-panel" style={{ flex: 1, padding: '1rem', textAlign: 'center' }}>
                        <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>トータルリターン</div>
                        <div style={{ fontSize: '1.5rem', fontWeight: 'bold', color: simResult.total_return_percent > 0 ? '#34d399' : '#f87171' }}>
                          {simResult.total_return_percent > 0 ? '+' : ''}{simResult.total_return_percent}%
                        </div>
                      </div>
                    </div>
                    <div style={{ display: 'flex', gap: '1rem', marginTop: '1rem' }}>
                      <div className="glass-panel" style={{ flex: 1, padding: '1rem', textAlign: 'center' }}>
                        <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>勝率</div>
                        <div style={{ fontSize: '1.2rem' }}>{simResult.win_rate}%</div>
                      </div>
                      <div className="glass-panel" style={{ flex: 1, padding: '1rem', textAlign: 'center' }}>
                        <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)' }}>総取引回数</div>
                        <div style={{ fontSize: '1.2rem' }}>{simResult.total_trades} 回</div>
                      </div>
                    </div>
                  </div>
                )}
              </div>

            </div>
          </div>
        )}
      </main>
    </div>
  )
}

export default App
