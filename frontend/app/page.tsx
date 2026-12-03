import { Suspense } from "react";
import { getHello } from "@/api/hello";
import { AskBox } from "@/components/AskBox";

async function HelloMessage() {
  const hello = await getHello().catch(() => null);

  if (!hello) {
    return <p className="text-red-600">Could not reach the backend.</p>;
  }
  return <p className="text-2xl font-semibold">{hello.message}</p>;
}

export default function Home() {
  return (
    <div className="flex flex-col flex-1 items-center justify-center gap-6">
      <Suspense fallback={<p>Loading...</p>}>
        <HelloMessage />
      </Suspense>
      <AskBox />
    </div>
  );
}
