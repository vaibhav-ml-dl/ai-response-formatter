type Props = {
  children: React.ReactNode;
};

function Container({ children }: Props) {
  return (
    <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
      {children}
    </div>
  );
}

export default Container;