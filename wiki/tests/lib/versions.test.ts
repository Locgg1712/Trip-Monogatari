import { describe, expect, it } from 'vitest';
import { formatVersionRange, getOriginMeta, isDeprecated } from '../../src/lib/versions';

describe('versions helpers', () => {
  it('formats single and multiple version ranges', () => {
    expect(formatVersionRange(['26.3'])).toBe('26.3');
    expect(formatVersionRange(['1.21.1', '26.1', '26.3'])).toBe('1.21.1 – 26.3');
    expect(formatVersionRange([])).toBe('');
  });

  it('distinguishes origin metadata and deprecated status', () => {
    expect(getOriginMeta('stellarity').shortLabel).toBe('Stellarity');
    expect(getOriginMeta('vanilla').shortLabel).toBe('Vanilla');
    expect(isDeprecated({ status: 'deprecated' })).toBe(true);
    expect(isDeprecated({ status: 'published' })).toBe(false);
  });
});
