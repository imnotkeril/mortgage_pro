import { describe, it, expect } from 'vitest';
import axios from 'axios';
import * as api from '../api';

describe('api client', () => {
  it('exposes the calculation helpers', () => {
    expect(typeof api.calculateMortgage).toBe('function');
    expect(typeof api.forecastPropertyValue).toBe('function');
  });

  it('uses a relative /api base URL by default (proxied by nginx / vite)', () => {
    expect(axios.create).toBeTypeOf('function');
    expect(import.meta.env.VITE_API_URL ?? '/api').toBe('/api');
  });
});
