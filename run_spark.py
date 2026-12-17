import asyncio
import spark_ill  # Registers the existing SPARK and trio illustrations.
import gen2

if __name__ == "__main__":
    asyncio.run(gen2.main())
