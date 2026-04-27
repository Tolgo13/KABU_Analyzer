export interface AnalysisResponse {
    ticker: string;
    company_name: string;
    target_date: string;
    signal: string;
    total_score: number;
    technical_score: number;
    fundamental_score: number;
    timing_score: number;
    technical_reasons: string[];
    fundamental_reasons: string[];
    timing_reasons: string[];
    explanation: string;
}

export const analyzeStock = async (ticker: string): Promise<AnalysisResponse> => {
    const response = await fetch('http://localhost:8000/api/v1/analyze', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ ticker: ticker.toUpperCase() }),
    });

    if (!response.ok) {
        const errorData = await response.json().catch(() => null);
        throw new Error(errorData?.detail || 'Analysis failed');
    }

    return response.json();
};

export interface SimulationResponse {
    ticker: string;
    initial_cash: number;
    final_value: number;
    total_return_percent: number;
    total_trades: number;
    win_rate: number;
}

export const simulateStock = async (ticker: string): Promise<SimulationResponse> => {
    const response = await fetch('http://localhost:8000/api/v1/simulate', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ ticker: ticker.toUpperCase() }),
    });

    if (!response.ok) {
        const errorData = await response.json().catch(() => null);
        throw new Error(errorData?.detail || 'Simulation failed');
    }

    return response.json();
};
