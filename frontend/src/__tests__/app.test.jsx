import { describe, it, expect, vi } from 'vitest';
import { render, screen, waitFor } from '@testing-library/react';
import App from '../App';

vi.mock('../api', async (importOriginal) => {
  const actual = await importOriginal();
  return {
    ...actual,
    calculateMortgage: vi.fn().mockResolvedValue({
      schedule: [{ month: 1, payment: 100, principal: 50, interest: 50, remainingLoan: 950 }],
      totalInterest: 50,
      totalPayments: 1050,
    }),
  };
});

describe('App', () => {
  it('renders and calculates on first load without user input', async () => {
    render(<App />);
    expect(screen.getAllByText(/Mortgage Calculator/i).length).toBeGreaterThan(0);
    const { calculateMortgage } = await import('../api');
    await waitFor(() => expect(calculateMortgage).toHaveBeenCalled());
  });
});
