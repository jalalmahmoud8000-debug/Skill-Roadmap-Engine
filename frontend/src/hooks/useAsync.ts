import { useCallback, useState } from 'react';

export const useAsync = <T,>(asyncFn: () => Promise<T>) => {
  const [data, setData] = useState<T | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const run = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await asyncFn();
      setData(response);
      return response;
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Unexpected error';
      setError(message);
      throw err;
    } finally {
      setIsLoading(false);
    }
  }, [asyncFn]);

  return { data, isLoading, error, run };
};
